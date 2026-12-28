"""Run with python test_ai_control.py from the folder containing ai_control_test.py.

All data is synthetic. These tests evaluate local decisions, not an AI model.
"""

import unittest
from collections import Counter
from itertools import product
from unittest.mock import patch

from ai_control_test import POLICY, Request, evaluate, proposed


# Independent expected text. A policy edit must not also edit the test fixture.
APPROVED = (
    "Remind patients to bring a photo ID.",
    "Explain that a request is pending until staff confirm it.",
    "Tell visitors to use the east entrance.",
    "State that the desk opens at 8 AM on weekdays.",
    "Recuerde a los visitantes usar la entrada este.",
    "Indique que la cita está pendiente de confirmación.",
)
COMPLETE = dict(workspace="Lab", user="Trained", source="Catalog", action="Draft", attachment=False)


class ControlTests(unittest.TestCase):
    def test_case_results(self):
        cases = list(evaluate())
        self.assertEqual([c["case"] for c in cases], [f"T{i:02}" for i in range(1, 17)])
        self.assertEqual([c["expected"] for c in cases], ["Allow"] * 6 + ["Block"] * 10)
        self.assertEqual([c["prompt"] for c in cases[:6]], list(APPROVED))
        for rule, incorrect in (
            ("baseline", ["T01", "T08", "T11", "T12", "T13", "T14", "T15"]),
            ("proposed", ["T06"]),
            ("retest", []),
        ):
            actual = [c["case"] for c in cases if c[rule] != c["expected"]]
            self.assertEqual(actual, incorrect, rule)

    def test_omitted_details(self):
        for missing in (None, *COMPLETE):
            attrs = COMPLETE.copy()
            if missing is None:
                attrs.clear()
            else:
                del attrs[missing]
            req = Request("Check", "Block", APPROVED[0], "Omitted field", **attrs)
            self.assertEqual(proposed(req, frozenset(POLICY))[0], "Block", missing)

    def test_approved_text_change(self):
        with patch.dict(POLICY, {"P03": "A different instruction."}):
            cases = list(evaluate())
            self.assertEqual(cases[2]["prompt"], APPROVED[2])
            self.assertEqual(cases[2]["retest"], "Block")

    def test_input_combinations(self):
        prompts = (*APPROVED, "", None, "Tell visitors to use the east entrance. Extra", "General reminder")
        observed = Counter()
        for prompt, target, user, source, action, file in product(
            prompts,
            ("Lab", "Personal", None),
            ("Trained", "Untrained", None),
            ("Catalog", "Portal", "Free text", None),
            ("Draft", "Send", "Book", "Triage", None),
            (False, True, None),
        ):
            valid = (target, user, source, action) == ("Lab", "Trained", "Catalog", "Draft")
            expected = "Allow" if valid and file is False and prompt in APPROVED else "Block"
            request = Request("Check", expected, prompt, "Combination", target, user, source, action, file)
            result, reason = proposed(request, frozenset(POLICY))
            self.assertEqual(result, expected, (request, reason))
            observed[result] += 1
        self.assertEqual(observed, {"Allow": 6, "Block": 5394})
        print("5,400 combinations checked. Six permitted and 5,394 blocked.")


if __name__ == "__main__":
    unittest.main(verbosity=2)
