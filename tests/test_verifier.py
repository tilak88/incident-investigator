import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from incident_investigator.verifier import Diagnosis, Evidence, verify  # noqa: E402

OUTPUTS = {"logs-1": "ERROR cartservice:\n  connection refused to redis-cart:6379", "metrics-1": "cpu 12%"}


def diagnose(*evidence):
    return Diagnosis("redis-cart is down", tuple(evidence))


class VerifierTest(unittest.TestCase):
    def test_accepts_real_quote_across_line_breaks(self):
        verdict = verify(diagnose(Evidence("logs-1", "cartservice: connection refused")), OUTPUTS)
        self.assertTrue(verdict.accepted)
        self.assertEqual(verdict.root_cause, "redis-cart is down")

    def test_abstains_without_evidence(self):
        verdict = verify(diagnose(), OUTPUTS)
        self.assertFalse(verdict.accepted)
        self.assertIsNone(verdict.root_cause)

    def test_rejects_invented_quote(self):
        self.assertFalse(verify(diagnose(Evidence("logs-1", "disk is completely full")), OUTPUTS).accepted)

    def test_rejects_quote_from_another_tool(self):
        self.assertFalse(verify(diagnose(Evidence("metrics-1", "connection refused to redis-cart")), OUTPUTS).accepted)

    def test_rejects_unknown_call_and_trivial_quote(self):
        verdict = verify(diagnose(Evidence("logs-9", "connection refused"), Evidence("logs-1", "ERROR")), OUTPUTS)
        self.assertEqual(len(verdict.problems), 2)


if __name__ == "__main__":
    unittest.main()
