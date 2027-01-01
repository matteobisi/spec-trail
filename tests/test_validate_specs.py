import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = REPO_ROOT / "tools" / "validate_specs.py"
SPEC = importlib.util.spec_from_file_location("validate_specs", VALIDATOR_PATH)
validate_specs = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = validate_specs
SPEC.loader.exec_module(validate_specs)


VALID_BODY = """# Spec: Example

AI assistance: none.

## Why

Reason.

## Scope

- In scope.

## Out of scope

- Out of scope.

## Requirements and acceptance criteria

- R1: Requirement.
- A1: Acceptance criterion.

## Security, privacy and compliance impact

Checked. No new data or supplier.

## Design

Small design.

## Alternatives considered

- Do nothing: rejected.

## Tasks

- [ ] Implement R1.

## Verification and evidence

Unit tests.

## Rollout and rollback

Ship behind a flag. Roll back by disabling it.

## Open questions

- None.
"""


def make_spec(
    *,
    title="Example change",
    status="draft",
    risk="medium",
    owner="Matteo Bisi",
    developer="Ada Lovelace",
    approver="TBD",
    body=VALID_BODY,
):
    return f"""---
title: "{title}"
status: {status}
risk: {risk}
owner: "{owner}"
developer: "{developer}"
approver: "{approver}"
created: 2026-12-26
updated: 2026-12-26
---

{body}"""


class ValidateSpecsTest(unittest.TestCase):
    def validate_text(self, text):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "0001-example.md"
            path.write_text(text, encoding="utf-8")
            count, errors = validate_specs.validate_paths([path])
        return count, errors

    def test_valid_draft_allows_tbd_approver(self):
        count, errors = self.validate_text(make_spec())
        self.assertEqual(count, 1)
        self.assertEqual(errors, [])

    def test_missing_developer_name_fails(self):
        count, errors = self.validate_text(make_spec(developer="TBD"))
        self.assertEqual(count, 1)
        self.assertTrue(any("developer must name a human" in error for error in errors))

    def test_approved_without_approver_fails(self):
        count, errors = self.validate_text(make_spec(status="approved", approver="TBD"))
        self.assertEqual(count, 1)
        self.assertTrue(any("approver must name a human" in error for error in errors))

    def test_high_risk_self_approval_fails(self):
        count, errors = self.validate_text(
            make_spec(
                status="approved",
                risk="high",
                owner="Matteo Bisi",
                developer="Ada Lovelace",
                approver="Matteo Bisi",
            )
        )
        self.assertEqual(count, 1)
        self.assertTrue(any("high-risk approver must differ from owner" in error for error in errors))

    def test_missing_section_fails(self):
        body = VALID_BODY.replace("## Rollout and rollback", "## Release notes")
        count, errors = self.validate_text(make_spec(body=body))
        self.assertEqual(count, 1)
        self.assertTrue(any("missing required section: ## Rollout and rollback" in error for error in errors))

    def test_valid_approved_high_risk_spec_passes(self):
        count, errors = self.validate_text(
            make_spec(
                status="approved",
                risk="high",
                owner="Matteo Bisi",
                developer="Ada Lovelace",
                approver="Grace Hopper",
            )
        )
        self.assertEqual(count, 1)
        self.assertEqual(errors, [])



class PlaceholderRegressionTest(unittest.TestCase):
    """Issue #4: ordinary words and CLI syntax are not placeholders."""

    def validate_text(self, text):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "0001-example.md"
            path.write_text(text, encoding="utf-8")
            return validate_specs.validate_paths([path])

    def test_todo_product_name_passes_when_approved(self):
        body = VALID_BODY.replace(
            "Reason.", 'Todo CLI: run todo add "<title>" to add a task.'
        )
        count, errors = self.validate_text(
            make_spec(
                title="Todo CLI deadlines",
                status="approved",
                approver="Grace Hopper",
                body=body,
            )
        )
        self.assertEqual(count, 1)
        self.assertEqual(errors, [])

    def test_real_placeholders_all_reported_in_one_run(self):
        body = VALID_BODY.replace(
            "Reason.", "TODO decide. TBD later. Owner is {{OWNER}}."
        )
        count, errors = self.validate_text(
            make_spec(status="approved", approver="Grace Hopper", body=body)
        )
        self.assertEqual(count, 1)
        placeholder_errors = [e for e in errors if "placeholder" in e]
        self.assertEqual(len(placeholder_errors), 3, errors)
        joined = "\n".join(placeholder_errors)
        for marker in ("'TODO'", "'TBD'", "'{{OWNER}}'"):
            self.assertIn(marker, joined)

    def test_uppercase_todo_in_title_still_fails(self):
        count, errors = self.validate_text(make_spec(title="TODO"))
        self.assertEqual(count, 1)
        self.assertTrue(any("title must not be" in e for e in errors))


class DefaultPathsTest(unittest.TestCase):
    """Issue #4: defaults work in a copied template without examples/."""

    def test_defaults_include_only_existing_directories(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs" / "specs").mkdir(parents=True)
            self.assertEqual(
                validate_specs.default_paths(root), [root / "docs" / "specs"]
            )
            (root / "examples").mkdir()
            self.assertEqual(
                validate_specs.default_paths(root),
                [root / "docs" / "specs", root / "examples"],
            )

    def test_defaults_empty_when_no_spec_directories(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(validate_specs.default_paths(Path(tmp)), [])

    def test_explicit_empty_path_still_fails_clearly(self):
        with tempfile.TemporaryDirectory() as tmp:
            count, errors = validate_specs.validate_paths([Path(tmp)])
        self.assertEqual(count, 0)
        self.assertTrue(any("No spec files found" in e for e in errors))

    def test_allow_empty_passes_fresh_template(self):
        with tempfile.TemporaryDirectory() as tmp:
            count, errors = validate_specs.validate_paths(
                [Path(tmp)], allow_empty=True
            )
        self.assertEqual((count, errors), (0, []))


if __name__ == "__main__":
    unittest.main()
