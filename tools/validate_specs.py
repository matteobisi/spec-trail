#!/usr/bin/env python3
"""Validate SpecTrail spec Markdown files.

Standard library only. The validator checks structure and accountability
fields. It does not judge whether a spec is correct or wise.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Iterable


REQUIRED_FIELDS = (
    "title",
    "status",
    "risk",
    "owner",
    "developer",
    "approver",
    "created",
    "updated",
)
ALLOWED_STATUSES = {"draft", "approved", "implemented", "superseded", "rejected"}
ALLOWED_RISKS = {"low", "medium", "high"}
REQUIRED_SECTIONS = (
    "Why",
    "Scope",
    "Out of scope",
    "Requirements and acceptance criteria",
    "Security, privacy and compliance impact",
    "Design",
    "Alternatives considered",
    "Tasks",
    "Verification and evidence",
    "Rollout and rollback",
    "Open questions",
)
EXCLUDED_FILENAMES = {"readme.md", "_template.md", "template.md", "0000-template.md"}
PLACEHOLDER_VALUES = {
    "",
    "tbd",
    "xxx",
    "name",
    "name surname",
    "your name",
    "owner",
    "developer",
    "approver",
    "unknown",
    "none assigned",
}
# Placeholder markers are explicit template leftovers. TODO and XXX are
# case-sensitive on purpose: "Todo" and "todo" are ordinary words, including
# product names, and must never block a spec. Ordinary CLI argument syntax
# such as "<title>" is not a placeholder either; only an explicit
# "<placeholder ...>" marker is.
PLACEHOLDER_PATTERNS = (
    re.compile(r"\{\{[^}]+\}\}"),
    re.compile(r"\bTBD\b", re.IGNORECASE),
    re.compile(r"\bTODO\b"),
    re.compile(r"\bXXX\b"),
    re.compile(r"<\s*placeholder\b[^>]*>", re.IGNORECASE),
)
FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n?", re.DOTALL)
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


@dataclass
class SpecDocument:
    path: Path
    text: str
    metadata: dict[str, str]
    body: str


def is_placeholder(value: str | None) -> bool:
    if value is None:
        return True
    cleaned = value.strip().strip('"').strip("'").strip()
    if cleaned.casefold() in PLACEHOLDER_VALUES:
        return True
    return any(pattern.search(cleaned) for pattern in PLACEHOLDER_PATTERNS)


def parse_front_matter(path: Path, text: str) -> tuple[dict[str, str], str, list[str]]:
    match = FRONT_MATTER_RE.match(text)
    if not match:
        return {}, text, [f"{path}: missing YAML front matter"]

    metadata: dict[str, str] = {}
    errors: list[str] = []
    for line_number, raw_line in enumerate(match.group(1).splitlines(), start=2):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            errors.append(f"{path}:{line_number}: invalid front matter line: {raw_line!r}")
            continue
        key, value = line.split(":", 1)
        key = key.strip().casefold()
        value = value.strip().strip('"').strip("'").strip()
        if key in metadata:
            errors.append(f"{path}:{line_number}: duplicate front matter field: {key}")
        metadata[key] = value

    return metadata, text[match.end() :], errors


def parse_iso_date(path: Path, field: str, value: str, errors: list[str]) -> date | None:
    if not DATE_RE.match(value):
        errors.append(f"{path}: {field} must use ISO date format YYYY-MM-DD, got {value!r}")
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        errors.append(f"{path}: {field} is not a valid calendar date: {value!r}")
        return None


def normalise_person(value: str) -> str:
    return " ".join(value.strip().casefold().split())


def validate_document(document: SpecDocument) -> list[str]:
    path = document.path
    metadata = document.metadata
    errors: list[str] = []

    for field in REQUIRED_FIELDS:
        if field not in metadata:
            errors.append(f"{path}: missing required front matter field: {field}")

    title = metadata.get("title", "")
    if "title" in metadata and is_placeholder(title):
        errors.append(f"{path}: title must not be empty or a placeholder")

    status = metadata.get("status", "").casefold()
    if "status" in metadata and status not in ALLOWED_STATUSES:
        allowed = ", ".join(sorted(ALLOWED_STATUSES))
        errors.append(f"{path}: status must be one of {allowed}, got {metadata.get('status')!r}")

    risk = metadata.get("risk", "").casefold()
    if "risk" in metadata and risk not in ALLOWED_RISKS:
        allowed = ", ".join(sorted(ALLOWED_RISKS))
        errors.append(f"{path}: risk must be one of {allowed}, got {metadata.get('risk')!r}")

    for field in ("owner", "developer"):
        if field in metadata and is_placeholder(metadata.get(field)):
            errors.append(f"{path}: {field} must name a human and must not be a placeholder")

    approver = metadata.get("approver", "")
    if status in {"approved", "implemented"} and is_placeholder(approver):
        errors.append(f"{path}: approver must name a human when status is {status}")

    if (
        status in {"approved", "implemented"}
        and risk == "high"
        and not is_placeholder(approver)
    ):
        approver_key = normalise_person(approver)
        for field in ("owner", "developer"):
            person = metadata.get(field, "")
            if not is_placeholder(person) and approver_key == normalise_person(person):
                errors.append(
                    f"{path}: high-risk approver must differ from {field} "
                    f"({approver!r} matches {person!r})"
                )

    created = None
    updated = None
    if "created" in metadata:
        created = parse_iso_date(path, "created", metadata["created"], errors)
    if "updated" in metadata:
        updated = parse_iso_date(path, "updated", metadata["updated"], errors)
    if created and updated and updated < created:
        errors.append(f"{path}: updated date must not be before created date")

    headings = {
        match.group(1).strip()
        for match in re.finditer(r"^##\s+(.+?)\s*$", document.body, re.MULTILINE)
    }
    for section in REQUIRED_SECTIONS:
        if section not in headings:
            errors.append(f"{path}: missing required section: ## {section}")

    if status in {"approved", "implemented"}:
        # Report every placeholder in one run. Stopping at the first match
        # hides the rest until the next approval attempt.
        matches = [
            match
            for pattern in PLACEHOLDER_PATTERNS
            for match in pattern.finditer(document.text)
        ]
        for match in sorted(matches, key=lambda m: (m.start(), m.group(0))):
            line = document.text.count("\n", 0, match.start()) + 1
            errors.append(
                f"{path}:{line}: placeholder {match.group(0)!r} is not allowed "
                f"when status is {status}"
            )

    return errors


def is_spec_file(path: Path) -> bool:
    return path.suffix.casefold() == ".md" and path.name.casefold() not in EXCLUDED_FILENAMES


def discover_files(paths: Iterable[Path]) -> tuple[list[Path], list[str]]:
    files: list[Path] = []
    errors: list[str] = []
    seen: set[Path] = set()

    for path in paths:
        if not path.exists():
            errors.append(f"{path}: path does not exist")
            continue
        candidates = [path] if path.is_file() else sorted(path.rglob("*.md"))
        for candidate in candidates:
            if not is_spec_file(candidate):
                continue
            resolved = candidate.resolve()
            if resolved not in seen:
                seen.add(resolved)
                files.append(candidate)

    return sorted(files), errors


def default_paths(project_root: Path | None = None) -> list[Path]:
    """Default spec locations, relative to the project that owns the validator.

    The validator lives in ``tools/`` at the project root, whether that root
    is this repository or a copied template project, possibly nested inside a
    monorepo. Defaults are therefore resolved from the validator location,
    not from the current working directory: run the command from anywhere,
    or pass explicit paths (resolved from the current directory) to validate
    somewhere else. ``docs/specs`` is included when it exists, ``examples``
    only when it exists, so a copied template without examples still works.
    """
    root = project_root if project_root is not None else Path(__file__).resolve().parents[1]
    return [
        candidate
        for candidate in (root / "docs" / "specs", root / "examples")
        if candidate.is_dir()
    ]


def validate_paths(
    paths: Iterable[Path], *, allow_empty: bool = False
) -> tuple[int, list[str]]:
    files, errors = discover_files(paths)
    if not files and not errors and not allow_empty:
        errors.append(
            "No spec files found. Pass a spec file or a directory containing "
            "specs, or run from a project root that contains docs/specs."
        )

    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            errors.append(f"{path}: could not read file: {exc}")
            continue
        metadata, body, parse_errors = parse_front_matter(path, text)
        errors.extend(parse_errors)
        if metadata:
            errors.extend(validate_document(SpecDocument(path, text, metadata, body)))

    return len(files), errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate SpecTrail spec Markdown files."
    )
    parser.add_argument(
        "paths",
        nargs="*",
        type=Path,
        help=(
            "Spec files or directories to validate, resolved from the current "
            "directory. With no paths, defaults to docs/specs and examples "
            "under the project root that contains this validator "
            "(tools/validate_specs.py), each included only when it exists, "
            "so the command works from any directory and in a copied "
            "template project nested in a monorepo."
        ),
    )
    args = parser.parse_args(argv)

    if args.paths:
        count, errors = validate_paths(args.paths)
    else:
        paths = default_paths()
        if not paths:
            print(
                "ERROR: no default spec directories found: neither docs/specs "
                "nor examples exists under the project root containing this "
                "validator. Copy the template so tools/validate_specs.py sits "
                "at the project root, or pass a spec file or directory.",
                file=sys.stderr,
            )
            return 1
        # A fresh copied template has no specs yet; that is a pass, not an
        # error. Explicit paths stay strict so a wrong path still fails.
        count, errors = validate_paths(paths, allow_empty=True)

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"Spec validation failed: {len(errors)} error(s) in {count} spec file(s).", file=sys.stderr)
        return 1

    print(f"Spec validation passed: {count} spec file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
