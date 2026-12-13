"""Deterministic validator for the AppSec Pre-Go-Live Kit.

Verifies structural parity between the human-facing checklist and the AI agent
skill (`appsec-vuln-reference`), ensuring sections, blocker annotations,
frontmatter metadata, and reference links never drift out of sync.
"""

from __future__ import annotations

import logging
import re
import sys
from dataclasses import dataclass
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
logger = logging.getLogger(__name__)

REPO_ROOT = Path(__file__).resolve().parent.parent
CHECKLIST_PATH = REPO_ROOT / "checklist" / "checklist-seguranca-pre-go-live.md"
SKILL_DIR = REPO_ROOT / "skill" / "appsec-vuln-reference"
SKILL_MD = SKILL_DIR / "SKILL.md"
SKILL_CHECKLIST = SKILL_DIR / "references" / "checklist.md"

EXPECTED_SECTION_COUNT = 26
REQUIRED_REFERENCE_FILES = (
    "checklist.md",
    "parameters.md",
    "taxonomies.md",
    "triage.md",
)
SECRET_PATTERNS = (
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"ghp_[A-Za-z0-9]{36}"),
    re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"),
)


@dataclass(frozen=True)
class ValidationReport:
    """Summary of kit validation results."""

    checklist_sections: list[int]
    skill_sections: list[int]
    checklist_blockers: int
    skill_blockers: int
    errors: list[str]


def extract_section_numbers(markdown_text: str) -> list[int]:
    """Extract numbered level-2 markdown section indices (`## N. ...`)."""
    return [int(m) for m in re.findall(r"^## (\d+)\.", markdown_text, flags=re.MULTILINE)]


def validate_frontmatter(skill_md_text: str) -> list[str]:
    """Validate required YAML frontmatter keys in `SKILL.md`."""
    errors: list[str] = []
    match = re.match(r"^---\r?\n(.*?)\r?\n---", skill_md_text, flags=re.DOTALL)
    if not match:
        return ["SKILL.md is missing valid YAML frontmatter block."]
    block = match.group(1)
    if not re.search(r"^name:\s*appsec-vuln-reference\s*$", block, flags=re.MULTILINE):
        errors.append("SKILL.md frontmatter must define `name: appsec-vuln-reference`.")
    if not re.search(r"^description:\s*.+", block, flags=re.MULTILINE):
        errors.append("SKILL.md frontmatter must define a non-empty `description`.")
    return errors


def scan_for_real_secrets(root: Path) -> list[str]:
    """Scan markdown and python files for accidentally committed secrets."""
    errors: list[str] = []
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix not in {".md", ".py", ".yml", ".yaml", ".toml"}:
            continue
        if ".venv" in path.parts or ".git" in path.parts:
            continue
        content = path.read_text(encoding="utf-8", errors="ignore")
        for pattern in SECRET_PATTERNS:
            if pattern.search(content):
                errors.append(f"Potential secret pattern `{pattern.pattern}` found in {path}")
    return errors


def validate_kit(repo_root: Path = REPO_ROOT) -> ValidationReport:
    """Run all structural, parity, and hygiene checks across the kit."""
    errors: list[str] = []
    checklist_path = repo_root / "checklist" / "checklist-seguranca-pre-go-live.md"
    skill_dir = repo_root / "skill" / "appsec-vuln-reference"
    skill_md = skill_dir / "SKILL.md"
    skill_checklist = skill_dir / "references" / "checklist.md"

    for required in (checklist_path, skill_md, skill_checklist):
        if not required.exists():
            errors.append(f"Missing required file: {required}")

    for ref_name in REQUIRED_REFERENCE_FILES:
        ref_path = skill_dir / "references" / ref_name
        if not ref_path.exists():
            errors.append(f"Missing skill reference file: {ref_path}")

    if errors:
        return ValidationReport([], [], 0, 0, errors)

    checklist_text = checklist_path.read_text(encoding="utf-8")
    skill_md_text = skill_md.read_text(encoding="utf-8")
    skill_checklist_text = skill_checklist.read_text(encoding="utf-8")

    errors.extend(validate_frontmatter(skill_md_text))

    checklist_sections = extract_section_numbers(checklist_text)
    skill_sections = extract_section_numbers(skill_checklist_text)
    expected = list(range(1, EXPECTED_SECTION_COUNT + 1))

    if checklist_sections != expected:
        errors.append(
            f"Checklist sections mismatch: expected 1..{EXPECTED_SECTION_COUNT}, "
            f"got {checklist_sections}"
        )
    if skill_sections != expected:
        errors.append(
            f"Skill checklist sections mismatch: expected 1..{EXPECTED_SECTION_COUNT}, "
            f"got {skill_sections}"
        )

    for profile in ("Perfil A", "Perfil B", "Perfil C"):
        if profile not in checklist_text:
            errors.append(f"Checklist is missing profile definition: {profile}")
        if profile not in skill_checklist_text:
            errors.append(f"Skill checklist is missing profile definition: {profile}")

    checklist_blockers = len(re.findall(r"\*\*Bloqueante\*\*", checklist_text))
    skill_blockers = len(re.findall(r"\[B\]", skill_checklist_text))
    if checklist_blockers < 80:
        errors.append(f"Unexpectedly low blocker count in checklist: {checklist_blockers}")
    if skill_blockers < 60:
        errors.append(f"Unexpectedly low [B] marker count in skill checklist: {skill_blockers}")

    errors.extend(scan_for_real_secrets(repo_root))

    return ValidationReport(
        checklist_sections=checklist_sections,
        skill_sections=skill_sections,
        checklist_blockers=checklist_blockers,
        skill_blockers=skill_blockers,
        errors=errors,
    )


def main() -> int:
    """CLI entrypoint."""
    report = validate_kit()
    logger.info(
        "Checklist sections=%d (blockers=%d) | Skill sections=%d (markers=%d)",
        len(report.checklist_sections),
        report.checklist_blockers,
        len(report.skill_sections),
        report.skill_blockers,
    )
    if report.errors:
        for err in report.errors:
            logger.error(err)
        return 1
    logger.info("All AppSec Pre-Go-Live Kit checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
