"""Synthetic reference tests; does not touch accounts or install software."""
import unittest
from dataclasses import replace
from decision import Environment, next_step, storage_step

class AdaptiveInstaller(unittest.TestCase):
    def setUp(self):
        self.base = Environment(source="ready", surface="chat-mobile")
    def assert_step(self, expected, **changes):
        self.assertEqual(next_step(replace(self.base, **changes)), expected)
    def test_01_unknown_source(self):
        self.assert_step(("EN-ATTENTE", "read-guide"), source="unknown")
    def test_02_no_github(self):
        self.assert_step(("IMPORT-MANUEL", "provide-guide"), source="unavailable")
    def test_03_wrong_source(self):
        self.assert_step(("SUSPENDU", "stop-source-mismatch"), source="mismatch")
    def test_04_explicit_free_overrides_native(self):
        self.assert_step(("FREE-PROJET", "add-or-guide-guide-file"), explicit_free=True, native_capability="verified", project="private-existing")
    def test_05_unknown_not_native(self):
        self.assert_step(("EN-ATTENTE", "check-private-project"), native_capability="unknown")
    def test_06_mobile_free_no_project(self):
        self.assert_step(("FREE-SESSION", "apply-guide-and-test"), project="unavailable")
    def test_07_project_permission(self):
        self.assert_step(("FREE-PROJET", "request-project-confirmation"), project="creatable")
    def test_08_project_manual_step(self):
        self.assert_step(("FREE-PROJET", "create-or-guide-private-project"), project="creatable", project_creation_confirmed=True)
    def test_09_ambiguous_project(self):
        self.assert_step(("SUSPENDU", "choose-existing-private-project"), project="ambiguous")
    def test_10_instructions_conflict(self):
        self.assert_step(("SUSPENDU", "resolve-instruction-conflict"), project="private-existing", instructions_conflict=True)
    def test_11_source_present(self):
        self.assert_step(("FREE-PROJET", "set-or-guide-project-instructions"), project="private-existing", project_guide="observed")
    def test_12_project_pending_test(self):
        self.assert_step(("FREE-PROJET", "test-new-project-chat"), project="private-existing", project_guide="observed", project_instructions="observed")
    def test_13_project_observed(self):
        self.assert_step(("PROJET-VERIFIE", "show-receipt"), project="private-existing", project_guide="observed", project_instructions="observed", project_tests="observed")
    def test_14_reported_not_verified(self):
        self.assert_step(("PROJET-RAPPORTE", "show-limited-receipt"), project="private-existing", project_guide="reported", project_instructions="observed", project_tests="observed")
    def test_15_native_integrity(self):
        self.assert_step(("NATIVE", "verify-native-source"), surface="chat-web", native_capability="verified")
    def test_16_native_inventory_conflict(self):
        self.assert_step(("SUSPENDU", "resolve-install-conflict"), native_capability="verified", native_integrity="verified", native_inventory="conflict")
    def test_17_native_no_permission(self):
        self.assert_step(("NATIVE", "request-install-confirmation"), native_capability="verified", native_integrity="verified", native_inventory="absent")
    def test_18_native_reuse(self):
        self.assert_step(("NATIVE", "install-or-reuse-and-reload"), native_capability="verified", native_integrity="verified", native_inventory="identical")
    def test_19_native_incomplete(self):
        self.assert_step(("NATIVE", "test-new-conversation"), native_capability="verified", native_integrity="verified", native_inventory="identical", native_reloaded=True, native_tests="reported")
    def test_20_native_verified(self):
        self.assert_step(("NATIVE-VERIFIE", "show-receipt"), native_capability="verified", native_integrity="verified", native_inventory="identical", native_reloaded=True, native_tests="observed")
    def test_21_codex_on_mobile_not_selected(self):
        self.assert_step(("FREE-SESSION", "apply-guide-and-test"), codex_tools="verified", project="unavailable")
    def test_22_codex_cli_verified(self):
        self.assert_step(("CODEX", "request-install-confirmation"), surface="codex", codex_tools="verified", native_integrity="verified", native_inventory="absent")
    def test_23_codex_free_request(self):
        self.assert_step(("FREE-SESSION", "apply-guide-and-test"), surface="codex", codex_tools="verified", explicit_free=True, project="unavailable")
    def test_24_session_verified(self):
        self.assert_step(("SESSION-VERIFIEE", "show-receipt"), project="unavailable", session_tests="observed")
    def test_25_storage_default(self):
        self.assertEqual(storage_step(), ("MANUEL", "prepare-export"))
    def test_26_storage_requires_consent(self):
        self.assertEqual(storage_step(requested=True, identity_private=True), ("MANUEL", "request-synthetic-test-consent"))
    def test_27_storage_readback_required(self):
        self.assertEqual(storage_step(requested=True, identity_private=True, consent=True, write_verified=True), ("MANUEL", "run-or-report-synthetic-test"))
    def test_28_storage_verified(self):
        self.assertEqual(storage_step(requested=True, identity_private=True, consent=True, write_verified=True, readback_exact=True), ("CONNECTEUR-VERIFIE", "show-test-receipt"))

    def test_29_native_integrity_unverifiable(self):
        self.assert_step(("EN-ATTENTE", "offer-portable"), native_capability="verified", native_integrity="unavailable")
    def test_30_inventory_unavailable(self):
        self.assert_step(("EN-ATTENTE", "offer-portable"), native_capability="verified", native_integrity="verified", native_inventory="unavailable")
    def test_31_codex_inventory_unavailable(self):
        self.assert_step(("EN-ATTENTE", "offer-portable"), surface="codex", codex_tools="verified", native_integrity="verified", native_inventory="unavailable")
    def test_32_failed_project_test(self):
        self.assert_step(("FREE-PROJET", "diagnose-or-offer-session"), project="private-existing", project_guide="observed", project_instructions="observed", project_tests="failed")

if __name__ == "__main__":
    unittest.main(verbosity=2)
