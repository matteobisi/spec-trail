#!/usr/bin/env python3
"""Report expired and soon-to-expire certificates from a JSON inventory.

The inventory contains names, owners, and expiry dates only. It must never
contain private keys or certificate secrets. Standard library only, no
network access.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Certificate:
    name: str
    owner: str
    expires_on: date


@dataclass(frozen=True)
class Finding:
    name: str
    owner: str
    expires_on: str
    days_remaining: int
    status: str


class InventoryError(ValueError):
    """Raised when the inventory cannot be trusted."""


def parse_date(value: Any, field: str) -> date:
    if not isinstance(value, str):
        raise InventoryError(f"{field} must be a string in YYYY-MM-DD format")
    try:
        parsed = date.fromisoformat(value)
    except ValueError as exc:
        raise InventoryError(f"{field} must be a valid YYYY-MM-DD date: {value!r}") from exc
    if parsed.isoformat() != value:
        raise InventoryError(f"{field} must use YYYY-MM-DD format: {value!r}")
    return parsed


def require_text(item: dict[str, Any], field: str, index: int) -> str:
    value = item.get(field)
    if not isinstance(value, str) or not value.strip():
        raise InventoryError(f"certificate {index}: {field} must be a non-empty string")
    return value.strip()


def load_inventory(path: Path) -> list[Certificate]:
    try:
        raw_text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise InventoryError(f"could not read inventory: {exc}") from exc

    try:
        payload = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise InventoryError(f"inventory is not valid JSON: {exc}") from exc

    if isinstance(payload, dict):
        items = payload.get("certificates")
        if not isinstance(items, list):
            raise InventoryError("inventory object must contain a 'certificates' list")
    elif isinstance(payload, list):
        items = payload
    else:
        raise InventoryError("inventory must be a JSON list or an object with a 'certificates' list")

    certificates: list[Certificate] = []
    for index, item in enumerate(items, start=1):
        if not isinstance(item, dict):
            raise InventoryError(f"certificate {index}: each entry must be a JSON object")
        certificates.append(
            Certificate(
                name=require_text(item, "name", index),
                owner=require_text(item, "owner", index),
                expires_on=parse_date(item.get("expires_on"), f"certificate {index}: expires_on"),
            )
        )
    return certificates


def build_findings(
    certificates: list[Certificate], today: date, days: int
) -> tuple[list[Finding], dict[str, int]]:
    findings: list[Finding] = []
    summary = {"total": len(certificates), "expired": 0, "expiring": 0, "ok": 0}

    for certificate in certificates:
        days_remaining = (certificate.expires_on - today).days
        if days_remaining < 0:
            status = "expired"
        elif days_remaining <= days:
            status = "expiring"
        else:
            status = "ok"
        summary[status] += 1
        if status != "ok":
            findings.append(
                Finding(
                    name=certificate.name,
                    owner=certificate.owner,
                    expires_on=certificate.expires_on.isoformat(),
                    days_remaining=days_remaining,
                    status=status,
                )
            )

    findings.sort(key=lambda finding: (finding.expires_on, finding.name.casefold(), finding.owner.casefold()))
    return findings, summary


def render_text(findings: list[Finding], summary: dict[str, int], today: date, days: int) -> str:
    lines = [
        f"Certificate expiry report for {today.isoformat()} (threshold: {days} days)",
        (
            f"Total: {summary['total']}  Expired: {summary['expired']}  "
            f"Expiring: {summary['expiring']}  OK: {summary['ok']}"
        ),
    ]
    if not findings:
        lines.append("No expired or expiring certificates found.")
        return "\n".join(lines)

    lines.append("")
    for finding in findings:
        if finding.status == "expired":
            age = abs(finding.days_remaining)
            timing = f"expired {age} day{'s' if age != 1 else ''} ago"
        elif finding.days_remaining == 0:
            timing = "expires today"
        else:
            timing = f"expires in {finding.days_remaining} day{'s' if finding.days_remaining != 1 else ''}"
        lines.append(
            f"{finding.status.upper()}: {finding.name} "
            f"(owner: {finding.owner}, expires_on: {finding.expires_on}, {timing})"
        )
    return "\n".join(lines)


def render_json(findings: list[Finding], summary: dict[str, int], today: date, days: int) -> str:
    payload = {
        "today": today.isoformat(),
        "threshold_days": days,
        "summary": summary,
        "findings": [asdict(finding) for finding in findings],
    }
    return json.dumps(payload, indent=2, sort_keys=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Report expired and soon-to-expire certificates from a JSON inventory."
    )
    parser.add_argument("inventory", type=Path, help="Path to the JSON certificate inventory")
    parser.add_argument(
        "--days",
        type=int,
        default=30,
        help="Report certificates expiring within this many days (default: 30)",
    )
    parser.add_argument(
        "--today",
        help="Use this YYYY-MM-DD date instead of the system date, for deterministic tests",
    )
    parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.days < 0:
        parser.error("--days must be zero or greater")

    try:
        today = parse_date(args.today, "--today") if args.today else date.today()
        certificates = load_inventory(args.inventory)
    except InventoryError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    findings, summary = build_findings(certificates, today, args.days)
    if args.format == "json":
        print(render_json(findings, summary, today, args.days))
    else:
        print(render_text(findings, summary, today, args.days))

    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
