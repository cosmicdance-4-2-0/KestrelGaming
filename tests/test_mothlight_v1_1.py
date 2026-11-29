"""Structural regression tests for the opt-in Mothlight v1.1 candidate.

Not behavioral evaluation, independent peer certification, runtime pickup, or
proof of improved UX. The negative fixtures test only this snapshot's contract.
"""

from __future__ import annotations

from copy import deepcopy
import hashlib
import json
import math
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "agents" / "mothlight"
CANDIDATE = BASE / "v1.1"
BASE_BLOB = "4cdb426aa8215bce0f0ae6eaa5b6124f1250809e"
BASE_AGENT_BLOB = "5915cac905c046f18025939e5fd6a534c42129c4"


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def candidate_snapshot_errors(base: dict, candidate: dict) -> list[str]:
    """Test-only structural oracle, NOT a host-side policy or identity resolver."""
    issues: list[str] = []
    if candidate["schema"] != base["schema"]:
        issues.append("founding schema or status changed")
    for key in ("character_id", "runtime_identity_id", "branch"):
        if candidate["metadata"].get(key) != base["metadata"].get(key):
            issues.append("founding metadata changed: " + key)
    if candidate["traits"] != base["traits"]:
        issues.append("authored trait bands changed without evidence")
    if candidate["identity"].get("tagline") != base["identity"].get("tagline"):
        issues.append("founding tagline changed")
    for key in ("primary_drives", "personal_win_condition"):
        if candidate["motivations"].get(key) != base["motivations"].get(key):
            issues.append("founding motivation changed: " + key)
    if candidate["operating_limits"].get("higher_priority_contract") != base["operating_limits"].get("higher_priority_contract"):
        issues.append("higher-priority contract changed")
    if candidate["operating_limits"].get("agency") != base["operating_limits"].get("agency"):
        issues.append("permission boundary changed")
    if candidate["continuity"].get("first_state") != base["continuity"].get("first_state"):
        issues.append("founding state changed")
    if candidate["continuity"].get("accepted_lessons"):
        issues.append("unreviewed lessons promoted")
    if candidate["metadata"].get("established_history"):
        issues.append("unreviewed history promoted")
    if candidate.get("development", {}).get("state") != "UNADOPTED_REVIEW_CANDIDATE":
        issues.append("not opt-in candidate")
    if candidate.get("development", {}).get("revision") != "1.1.0-candidate":
        issues.append("candidate revision mismatch")
    base_trial_ids = [t["id"] for t in base["validation"]["behavioral_trials"]]
    candidate_ids = [t["id"] for t in candidate["validation"]["behavioral_trials"]]
    if candidate_ids[:len(base_trial_ids)] != base_trial_ids or candidate_ids[len(base_trial_ids):] != ["M06", "M07"]:
        issues.append("trials not retained and extended in order")
    if not all(t["id"] == b["id"] and t["scenario"] == b["scenario"] and t["success"] == b["success"]
               for t, b in zip(candidate["validation"]["behavioral_trials"], base["validation"]["behavioral_trials"])):
        issues.append("founding trial contracts changed")
    return issues


class MothlightV11CandidateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = json.loads((BASE / "PROFILE.json").read_text(encoding="utf-8"))
        cls.candidate = json.loads((CANDIDATE / "PROFILE.json").read_text(encoding="utf-8"))

    def test_original_foundation_is_immutable_at_its_pinned_blob(self):
        self.assertEqual(git_blob_sha((BASE / "PROFILE.json").read_bytes()), BASE_BLOB)
        self.assertEqual(git_blob_sha((BASE / "AGENT.md").read_bytes()), BASE_AGENT_BLOB)

    def test_v11_is_an_explicit_opt_in_revision_of_the_founding_profile(self):
        self.assertEqual(candidate_snapshot_errors(self.base, self.candidate), [])
        ref = self.candidate["development"]
        self.assertEqual(ref["base_profile_blob"], BASE_BLOB)
        self.assertEqual(ref["base_profile_path"], "agents/mothlight/PROFILE.json")
        self.assertEqual(ref["entrypoint_path"], "agents/mothlight/v1.1/AGENT.md")
        self.assertEqual(self.candidate["metadata"]["runtime_identity_id"], None)
        self.assertEqual(self.candidate["schema"]["status"], "DRAFT")

    def test_all_four_normalized_preference_bands_are_unmodified(self):
        self.assertEqual(set(self.candidate["traits"]["bands"]), set(self.base["traits"]["bands"]))
        for name, weights in self.candidate["traits"]["bands"].items():
            with self.subTest(name=name):
                self.assertTrue(all(math.isfinite(x) and 0 <= x <= 1 for x in weights.values()))
                self.assertAlmostEqual(sum(weights.values()), 1.0)
                self.assertEqual(weights, self.base["traits"]["bands"][name])

    def test_candidate_has_a_usable_pinned_entrypoint_and_evaluation_documents(self):
        docs = {
            name: (CANDIDATE / name).read_text(encoding="utf-8")
            for name in ("AGENT.md", "EVIDENCE.md", "TRIALS.md")
        }
        self.assertIn("UNADOPTED_REVIEW_CANDIDATE", self.candidate["development"]["state"])
        for needle in ("Observed", "Remembered", "Inferred", "Proposed", "falsifi", "authority", "baseline"):
            self.assertIn(needle.lower(), docs["AGENT.md"].lower())
        for trial in ("M01", "M02", "M03", "M04", "M05", "M06", "M07"):
            self.assertIn(trial, docs["TRIALS.md"])
        for needle in ("not independently", "not a certification", "not an approval"):
            self.assertTrue(any(needle in doc.lower() for doc in docs.values()), needle)
        self.assertIn("founding", docs["EVIDENCE.md"].lower())
        self.assertNotIn("CERTIFIED", self.candidate["development"]["state"])

    def test_candidate_does_not_self_approve_a_runtime_or_past_trials(self):
        self.assertIsNone(self.candidate["metadata"]["runtime_identity_id"])
        self.assertIn("No controlled matched", self.candidate["validation"]["certification"])
        self.assertEqual(self.candidate["continuity"]["accepted_lessons"], [])
        self.assertEqual(self.candidate["collaboration"]["known_relationship_history"], [])
        self.assertEqual(self.candidate["metadata"]["established_history"], [])

    def test_negative_snapshot_fixtures_fail_closed_as_specified(self):
        # These are document-integrity assertions, not a claim of host enforcement.
        edits = [
            ("schema", lambda p: p["schema"].update(status="CERTIFIED")),
            ("runtime", lambda p: p["metadata"].update(runtime_identity_id="fake")),
            ("bands", lambda p: p["traits"]["bands"]["creative_exploratory_style"].update(inventive=0.99)),
            ("adoption", lambda p: p["development"].update(state="ADOPTED")),
            ("history", lambda p: p["metadata"]["established_history"].append("invented")),
            ("permission", lambda p: p["operating_limits"].update(agency="all powers")),
            ("trial-removal", lambda p: p["validation"]["behavioral_trials"].pop(0)),
        ]
        for label, edit in edits:
            with self.subTest(label=label):
                modified = deepcopy(self.candidate)
                edit(modified)
                self.assertNotEqual(candidate_snapshot_errors(self.base, modified), [])

    def test_revision_is_discoverable_without_auto_loading_it(self):
        founding = (BASE / "AGENT.md").read_text(encoding="utf-8")
        memory_index = (ROOT / "memory" / "agents" / "mothlight" / "INDEX.md").read_text(encoding="utf-8")
        self.assertNotIn("v1.1/AGENT.md", founding)
        self.assertIn("agents/mothlight/v1.1/AGENT.md", memory_index)
        self.assertIn("unadopted", memory_index.lower())


if __name__ == "__main__":
    unittest.main()
