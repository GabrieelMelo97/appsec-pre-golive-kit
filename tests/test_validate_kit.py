"""Automated test suite for the AppSec Pre-Go-Live Kit.

Compatible with both Python's built-in `unittest` and `pytest`.
"""

from __future__ import annotations

import unittest
from pathlib import Path

from scripts.validate_kit import (
    EXPECTED_SECTION_COUNT,
    extract_section_numbers,
    validate_frontmatter,
    validate_kit,
)


class TestAppSecKit(unittest.TestCase):
    """Verify checklist/skill parity, frontmatter, and repository hygiene."""

    def test_full_kit_passes_validation(self) -> None:
        """The repository checklist and skill must pass all structural and hygiene checks."""
        report = validate_kit()
        self.assertEqual(report.errors, [], f"Validation errors found: {report.errors}")
        self.assertEqual(len(report.checklist_sections), EXPECTED_SECTION_COUNT)
        self.assertEqual(len(report.skill_sections), EXPECTED_SECTION_COUNT)
        self.assertEqual(report.checklist_sections, report.skill_sections)

    def test_extract_section_numbers(self) -> None:
        """Section extractor parses numbered level-2 headings only."""
        sample = "# Title\n## 1. Auth\n### 1.1 Sub\n## 2. Session\n## Referências\n"
        self.assertEqual(extract_section_numbers(sample), [1, 2])

    def test_frontmatter_validation_rejects_missing_block(self) -> None:
        """Missing YAML frontmatter must be flagged."""
        errors = validate_frontmatter("# No frontmatter here")
        self.assertTrue(len(errors) > 0)

    def test_adrs_exist(self) -> None:
        """Core Architecture Decision Records must be present in docs/adr/."""
        adr_dir = Path(__file__).resolve().parent.parent / "docs" / "adr"
        adrs = sorted(adr_dir.glob("*.md"))
        self.assertGreaterEqual(len(adrs), 3)


if __name__ == "__main__":
    unittest.main()
