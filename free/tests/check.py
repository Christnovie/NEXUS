"""Recette locale du paquet Free. Dépendance facultative de recette: jsonschema.
Aucun réseau, aucun compte, aucun fichier d'élève. Ne teste pas le comportement du modèle.
"""
import copy
import hashlib
import json
import re
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
schema = json.loads((ROOT / "checkpoint.schema.json").read_text())
fixture = json.loads((ROOT / "examples/checkpoint-fictif.json").read_text())
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)

def valid(record):
    return validator.is_valid(record) and (
        record["revision"] == 1 or (
            record["parent_revision"] == record["revision"] - 1
            and record["checkpoint_id"] != record["parent_checkpoint_id"]
        )
    )

def relationship(parent, child):
    if not valid(parent) or not valid(child):
        return "invalid"
    if (parent["learner_id"], parent["curriculum_id"]) != (child["learner_id"], child["curriculum_id"]):
        return "foreign"
    if parent["checkpoint_id"] == child["checkpoint_id"]:
        return "same" if parent == child else "conflict"
    if (child["parent_checkpoint_id"] == parent["checkpoint_id"]
            and child["parent_revision"] == parent["revision"]):
        return "direct-descendant"
    if child["parent_checkpoint_id"] == parent["parent_checkpoint_id"]:
        return "conflict"
    return "unknown"

def update(data, **changes):
    return dict(copy.deepcopy(data), **changes)

passed = []
def check(name, condition):
    assert condition, name
    passed.append(name)

check("schema-synthetic-fixture", valid(fixture))
check("invalid-missing-field", not valid({k:v for k,v in fixture.items() if k != "next_action"}))
check("invalid-other-schema", not valid(update(fixture, schema="unknown")))
check("invalid-revision-zero", not valid(update(fixture, revision=0)))
check("invalid-genesis-parent", not valid(update(fixture, parent_revision=1)))
next_revision = update(fixture, revision=2, parent_revision=1, checkpoint_id="demo-revision-2", parent_checkpoint_id=fixture["checkpoint_id"])
check("direct-descendant", relationship(fixture, next_revision) == "direct-descendant")
check("same-export-idempotence", relationship(fixture, fixture) == "same")
check("same-id-content-conflict", relationship(fixture, update(fixture, next_action="Different")) == "conflict")
check("fork-conflict", relationship(next_revision, update(next_revision, checkpoint_id="demo-fork")) == "conflict")
check("foreign-curriculum", relationship(fixture, update(next_revision, curriculum_id="other-demo")) == "foreign")
check("foreign-learner", relationship(fixture, update(next_revision, learner_id="other-demo")) == "foreign")
check("invalid-parent-revision", not valid(update(next_revision, parent_revision=2)))
check("invalid-self-parent", not valid(update(next_revision, parent_checkpoint_id=next_revision["checkpoint_id"])))
check("unknown-lineage", relationship(fixture, update(next_revision, parent_checkpoint_id="unknown-parent")) == "unknown")
bad = copy.deepcopy(fixture); bad["competencies"][0]["level"] = 6
check("invalid-level", not valid(bad))
guide = (ROOT / "NEXUS-FREE.md").read_text()
check("two-option-menu", "**NEXUS Universal Academy**\n- Nouvel apprenant\n- Apprenant existant\n" in guide)
check("module-catalog-36", len(re.findall(r"^- [a-z][a-z0-9-]+ \([0-9]+\.[0-9]+\.[0-9]+\) :", guide, re.M)) == 36)
check("manual-fallback", all(x in guide for x in ("FREE-MANUEL", "EXPORT PRÉPARÉ", "Aucune écriture réelle avant recette", "Ne jamais utiliser GitHub public")))
check("all-storage-candidates", all(x in guide for x in ("Dropbox", "Box", "Notion")))
check("free-recipe-16", len(re.findall(r"^\| F[0-9]{2} \|", (ROOT / "tests/RECETTE.md").read_text(), re.M)) == 16)
# Scan only the allowlisted new public files; no real profile/checkpoint material.
allowed = ["README.md","NEXUS-FREE.md","checkpoint.schema.json","examples/checkpoint-fictif.json","tests/RECETTE.md","tests/check.py"]
needles = [r"(?i)-----BEGIN [A-Z ]*PRIVATE KEY-----", r"\bgh[pousr]_[A-Za-z0-9]{20,}\b", r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", r"drive\.google\.com/(?:drive|file)/"]
for path in allowed:
    data = (ROOT/path).read_text()
    assert not any(re.search(n, data) for n in needles), "privacy pattern detected"
check("allowlist-privacy-patterns", True)
print(json.dumps({"passed":len(passed),"names":passed,"scope":"local-static-and-synthetic; no Free account test"},ensure_ascii=False))
