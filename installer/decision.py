"""Reference decision model for the NEXUS adaptive installer's next step.
Pure logic: no I/O, no inference of account privileges, no installation.
An actual host must supply observed or explicitly reported facts.
"""
from dataclasses import dataclass
from typing import Literal

@dataclass(frozen=True)
class Environment:
    # "unknown" is never equivalent to "yes".
    source: str = "unknown"  # unknown, ready (guide actually read), unavailable, mismatch
    surface: str = "unknown"  # chat-mobile, chat-web, codex, other, unknown
    explicit_free: bool = False
    native_capability: str = "unknown"  # verified, unavailable, unknown
    native_integrity: str = "unknown"  # verified, unavailable, mismatch, unknown
    native_inventory: str = "unknown"  # identical, absent, conflict, unknown
    native_confirmed: bool = False
    native_reloaded: bool = False
    native_tests: str = "pending"  # observed, reported, failed, pending
    codex_tools: str = "unknown"  # verified, unavailable, unknown
    codex_permission: bool = False
    codex_reloaded: bool = False
    codex_tests: str = "pending"
    project: str = "unknown"  # private-existing, creatable, unavailable, unknown, ambiguous
    project_creation_confirmed: bool = False
    instructions_conflict: bool = False
    project_guide: str = "pending"  # observed, reported, pending
    project_instructions: str = "pending"  # observed, reported, pending
    project_tests: str = "pending"  # observed, reported, failed, pending
    session_tests: str = "pending"  # observed, reported, failed, pending

def next_step(e: Environment):
    """Return (route, action). No action is performed by this function."""
    if e.source == "mismatch":
        return "SUSPENDU", "stop-source-mismatch"
    if e.source == "unknown":
        return "EN-ATTENTE", "read-guide"
    if e.source == "unavailable":
        return "IMPORT-MANUEL", "provide-guide"
    # User chooses Free explicitly; a paid account is not a requirement.
    if not e.explicit_free and e.surface == "codex" and e.codex_tools == "verified":
        if e.native_integrity == "mismatch":
            return "SUSPENDU", "stop-native-integrity"
        if e.native_integrity == "unavailable":
            return "EN-ATTENTE", "offer-portable"
        if e.native_integrity != "verified":
            return "CODEX", "verify-native-source"
        if e.native_inventory == "conflict":
            return "SUSPENDU", "resolve-install-conflict"
        if e.native_inventory == "unavailable":
            return "EN-ATTENTE", "offer-portable"
        if e.native_inventory == "unknown":
            return "CODEX", "inspect-existing-install"
        if e.native_inventory == "absent" and not e.codex_permission:
            return "CODEX", "request-install-confirmation"
        if not e.codex_reloaded:
            return "CODEX", "install-or-reuse-and-reload"
        if e.codex_tests == "observed":
            return "CODEX-VERIFIE", "show-receipt"
        if e.codex_tests == "failed":
            return "CODEX", "diagnose-or-offer-portable"
        return "CODEX", "test-new-conversation"
    if not e.explicit_free and e.surface in ("chat-mobile", "chat-web") and e.native_capability == "verified":
        if e.native_integrity == "mismatch":
            return "SUSPENDU", "stop-native-integrity"
        if e.native_integrity == "unavailable":
            return "EN-ATTENTE", "offer-portable"
        if e.native_integrity != "verified":
            return "NATIVE", "verify-native-source"
        if e.native_inventory == "conflict":
            return "SUSPENDU", "resolve-install-conflict"
        if e.native_inventory == "unavailable":
            return "EN-ATTENTE", "offer-portable"
        if e.native_inventory == "unknown":
            return "NATIVE", "inspect-existing-install"
        if e.native_inventory == "absent" and not e.native_confirmed:
            return "NATIVE", "request-install-confirmation"
        if not e.native_reloaded:
            return "NATIVE", "install-or-reuse-and-reload"
        if e.native_tests == "observed":
            return "NATIVE-VERIFIE", "show-receipt"
        if e.native_tests == "failed":
            return "NATIVE", "diagnose-or-offer-portable"
        return "NATIVE", "test-new-conversation"
    # Never infer native support or a shell when unknown.
    if e.project == "ambiguous":
        return "SUSPENDU", "choose-existing-private-project"
    if e.project == "unknown":
        return "EN-ATTENTE", "check-private-project"
    if e.project == "creatable":
        return "FREE-PROJET", "create-or-guide-private-project" if e.project_creation_confirmed else "request-project-confirmation"
    if e.project == "private-existing":
        if e.instructions_conflict:
            return "SUSPENDU", "resolve-instruction-conflict"
        if e.project_guide == "pending":
            return "FREE-PROJET", "add-or-guide-guide-file"
        if e.project_instructions == "pending":
            return "FREE-PROJET", "set-or-guide-project-instructions"
        if e.project_tests == "failed":
            return "FREE-PROJET", "diagnose-or-offer-session"
        if e.project_tests == "pending":
            return "FREE-PROJET", "test-new-project-chat"
        if (e.project_tests == "observed" and e.project_guide == "observed"
                and e.project_instructions == "observed"):
            return "PROJET-VERIFIE", "show-receipt"
        if e.project_tests in ("observed", "reported"):
            return "PROJET-RAPPORTE", "show-limited-receipt"
    if e.project == "unavailable":
        if e.session_tests == "observed":
            return "SESSION-VERIFIEE", "show-receipt"
        if e.session_tests == "reported":
            return "SESSION-RAPPORTEE", "show-limited-receipt"
        if e.session_tests == "failed":
            return "FREE-SESSION", "diagnose"
        return "FREE-SESSION", "apply-guide-and-test"
    return "EN-ATTENTE", "clarify-capability"

def storage_step(*, requested=False, identity_private=False, consent=False,
                 write_verified=False, readback_exact=False):
    """A connector is never the default, never activated by catalogue presence."""
    if not requested:
        return "MANUEL", "prepare-export"
    if not identity_private:
        return "MANUEL", "verify-private-destination"
    if not consent:
        return "MANUEL", "request-synthetic-test-consent"
    if not write_verified or not readback_exact:
        return "MANUEL", "run-or-report-synthetic-test"
    return "CONNECTEUR-VERIFIE", "show-test-receipt"
