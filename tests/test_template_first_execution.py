"""First-execution smoke test and template drift checks (issue #4).

Simulates a new adopter: copy template/ to a fresh directory, fill the
minimal fields, validate with the documented default command, write a
draft spec, approve it, and validate again. No workarounds allowed.
"""

import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = REPO_ROOT / "template"

# Files duplicated verbatim from upstream into the template. If one side
# changes, the other must change in the same review; this test is the
# drift guard. Adopter-shortened files (foundational files, specs and ADR
# READMEs) are deliberately not in this list.
VERBATIM_COPIES = (
    ("docs/workflow.md", "template/docs/workflow.md"),
    ("docs/compliance.md", "template/docs/compliance.md"),
    ("tools/validate_specs.py", "template/tools/validate_specs.py"),
    ("docs/specs/_template.md", "template/docs/specs/_template.md"),
    ("docs/adr/0000-template.md", "template/docs/adr/0000-template.md"),
    (".github/pull_request_template.md", "template/.github/pull_request_template.md"),
    (
        ".gitlab/merge_request_templates/Default.md",
        "template/.gitlab/merge_request_templates/Default.md",
    ),
    (
        "examples/ci/github-actions-validate.yml",
        "template/examples/ci/github-actions-validate.yml",
    ),
    ("examples/ci/gitlab-ci.yml", "template/examples/ci/gitlab-ci.yml"),
    ("prompts/README.md", "template/prompts/README.md"),
    (
        "prompts/01-project-initialization.md",
        "template/prompts/01-project-initialization.md",
    ),
    ("prompts/new-feature.md", "template/prompts/new-feature.md"),
)

REQUIRED_TEMPLATE_PATHS = (
    "README.md",
    "AGENTS.md",
    "CONSTITUTION.md",
    "CONTEXT.md",
    "SECURITY.md",
    "CHANGELOG.md",
    "SPECTRAIL_VERSION",
    "docs/workflow.md",
    "docs/compliance.md",
    "docs/specs/README.md",
    "docs/specs/_template.md",
    "docs/adr/README.md",
    "docs/adr/0000-template.md",
    "tools/validate_specs.py",
    ".github/pull_request_template.md",
    ".gitlab/merge_request_templates/Default.md",
    "examples/ci/github-actions-validate.yml",
    "examples/ci/gitlab-ci.yml",
    "prompts/README.md",
    "prompts/01-project-initialization.md",
    "prompts/new-feature.md",
)

SPEC_BODY = """# Spec: Todo CLI deadlines

AI assistance: drafted with AI assistance, reviewed by the named developer.

## Why

Todo users need deadlines. Run todo add "<title>" today; dates come next.

## Scope

- Add an optional due date.

## Out of scope

- Reminders and notifications.

## Requirements and acceptance criteria

- R1: A task may carry a due date.
- A1: Given a task with a due date, when listing, then the date is shown.

## Security, privacy and compliance impact

Checked. Local data only, no new supplier.

## Design

Store the date next to the title.

## Alternatives considered

- Do nothing: rejected, deadlines are the request.

## Tasks

- [ ] Implement R1.

## Verification and evidence

Unit tests plus this validator run.

## Rollout and rollback

Ship it. Roll back by reverting the change.

## Open questions

- None.
"""


def make_spec(status, approver):
    return f"""---
title: "Todo CLI deadlines"
status: {status}
risk: medium
owner: "Ada Lovelace"
developer: "Grace Hopper"
approver: "{approver}"
created: 2027-01-01
updated: 2027-01-01
---

{SPEC_BODY}"""


class TemplateSyncTest(unittest.TestCase):
    def test_template_contains_everything_the_method_requires(self):
        for relative in REQUIRED_TEMPLATE_PATHS:
            self.assertTrue((TEMPLATE / relative).is_file(), relative)

    def test_verbatim_copies_do_not_drift(self):
        for upstream, copied in VERBATIM_COPIES:
            self.assertEqual(
                (REPO_ROOT / upstream).read_bytes(),
                (REPO_ROOT / copied).read_bytes(),
                f"{copied} drifted from {upstream}; update both in one review",
            )

    def test_guided_playbooks_keep_human_gates(self):
        init = (TEMPLATE / "prompts" / "01-project-initialization.md").read_text(
            encoding="utf-8"
        )
        feature = (TEMPLATE / "prompts" / "new-feature.md").read_text(
            encoding="utf-8"
        )
        # Invocation is plain language, no vendor command system required.
        self.assertIn("prompts/01-project-initialization.md", init)
        self.assertIn("prompts/new-feature.md", feature)
        # Both stop at a human approval gate and never self-approve.
        for text in (init, feature):
            self.assertIn("approval gate", text)
            self.assertIn("never", text.casefold())
        self.assertIn("Stop at the gate", init)
        self.assertIn("Stop at the gate", feature)
        # Anti-questionnaire rules and recorded assumptions survive edits.
        self.assertIn("One question at a time", init)
        self.assertIn("assumption", init.casefold())
        self.assertIn("assumption", feature.casefold())

    def test_version_references_agree(self):
        version = (TEMPLATE / "SPECTRAIL_VERSION").read_text(encoding="utf-8")
        readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        changelog = (REPO_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn("early v0.3 (unreleased)", version)
        self.assertIn("early, v0.3, not yet released", readme)
        self.assertIn("Added in v0.3", changelog)

    def test_github_actions_example_pins_actions_by_sha(self):
        text = (REPO_ROOT / "examples/ci/github-actions-validate.yml").read_text(
            encoding="utf-8"
        )
        uses = re.findall(r"uses:\s*(\S+)", text)
        self.assertTrue(uses)
        for action in uses:
            self.assertRegex(action, r"@[0-9a-f]{40}$", action)


class FirstExecutionSmokeTest(unittest.TestCase):
    def run_validator(self, project, cwd):
        return subprocess.run(
            [sys.executable, str(project / "tools" / "validate_specs.py")],
            cwd=cwd,
            capture_output=True,
            text=True,
        )

    def test_fresh_copy_draft_then_approved_validates_by_default(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "nested" / "my-project"
            shutil.copytree(TEMPLATE, project)

            # Fill minimal adopter fields, including the origin record.
            for path in project.rglob("*"):
                if path.is_file() and path.suffix in {".md", ""}:
                    text = path.read_text(encoding="utf-8")
                    filled = re.sub(r"\{\{[^}]+\}\}", "filled by adopter", text)
                    if filled != text:
                        path.write_text(filled, encoding="utf-8")
            self.assertIn(
                "origin_commit: filled by adopter",
                (project / "SPECTRAIL_VERSION").read_text(encoding="utf-8"),
            )

            # Fresh copy, no specs yet, run from outside the project:
            # the documented default command passes with zero spec files.
            result = self.run_validator(project, cwd=tmp)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("0 spec file(s)", result.stdout)

            # Draft spec with approver TBD, then approved with a named
            # approver. "Todo" in the title and "<title>" in the body are
            # ordinary text, not placeholders.
            spec = project / "docs" / "specs" / "0001-todo-cli-deadlines.md"
            spec.write_text(make_spec("draft", "TBD"), encoding="utf-8")
            result = self.run_validator(project, cwd=tmp)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("1 spec file(s)", result.stdout)

            spec.write_text(make_spec("approved", "Alan Turing"), encoding="utf-8")
            result = self.run_validator(project, cwd=project)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("1 spec file(s)", result.stdout)


if __name__ == "__main__":
    unittest.main()
