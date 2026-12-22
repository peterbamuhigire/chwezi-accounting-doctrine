"""IFRS for SMEs rules that were wrong, or silent about their edition, before
2026-12-22.

Evidence: the IFRS Foundation mark-up of the third edition against the 2015
edition (see doctrine/references/ifrs-for-smes-third-edition-transition.md).
These tests guard wording; they do not verify an accounting conclusion.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ACTIVE = ("skills", "doctrine", "references", "governance", "templates", "examples")
TRANSITION = "ifrs-for-smes-third-edition-transition.md"
SMES = "skills/02-ifrs-core-standards/ifrs-for-smes-equivalents/"
EDITION_DEPENDENT = (
    "doctrine/references/ifrs-for-smes-default.md",
    SMES + "SKILL.md",
    SMES + "references/full-ifrs-to-sme-mapping.md",
    "skills/02-ifrs-core-standards/ifrs-revenue-recognition/SKILL.md",
    "skills/02-ifrs-core-standards/ifrs-revenue-recognition/references/section-23-summary.md",
)
NEGATED = re.compile(r"\bno\b|\bneither\b|\bnot\b|that was an error", re.IGNORECASE)


def accrual_model_offers(text):
    """Lines that present an accrual model without saying that none exists."""
    return [line.strip() for line in text.splitlines()
            if re.search(r"accrual[- ]model", line, re.IGNORECASE) and not NEGATED.search(line)]


class SmesEditionTests(unittest.TestCase):
    def test_no_active_document_offers_a_grant_accrual_model(self):
        offers = {}
        for directory in ACTIVE:
            for path in (ROOT / directory).rglob("*.md"):
                found = accrual_model_offers(path.read_text(encoding="utf-8-sig"))
                if found:
                    offers[path.relative_to(ROOT).as_posix()] = found
        self.assertEqual(offers, {})

    def test_the_original_wording_would_be_caught(self):
        self.assertTrue(accrual_model_offers(
            "| 24 | Government grants | Performance / accrual model; grants linked to assets. |"))

    def test_edition_dependent_files_point_to_the_transition_reference(self):
        for relative in EDITION_DEPENDENT:
            with self.subTest(relative):
                text = (ROOT / relative).read_text(encoding="utf-8-sig")
                self.assertIn(TRANSITION, text)
                self.assertIn("2027-01-01", text)

    def test_investment_property_is_not_offered_as_a_free_choice(self):
        text = (ROOT / EDITION_DEPENDENT[0]).read_text(encoding="utf-8-sig")
        self.assertNotIn("Cost or fair-value-through-P&L choice", text)
        self.assertNotIn("entity choice for all", text)


if __name__ == "__main__":
    unittest.main()
