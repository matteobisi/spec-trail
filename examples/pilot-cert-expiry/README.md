# Cert Expiry Watch

Cert Expiry Watch is the SpecTrail pilot example. It reads a local JSON inventory of certificates and reports which ones are expired or expiring soon.

It is intentionally small: Python standard library only, no network access, no secrets, and no production integration.

The change record is in [`spec.md`](spec.md). It is still a draft and needs a named approver.

## Inventory format

Either a JSON list:

```json
[
  {
    "name": "api.example.internal",
    "owner": "Platform Team",
    "expires_on": "2027-01-15"
  }
]
```

Or an object with a `certificates` list:

```json
{
  "certificates": [
    {
      "name": "api.example.internal",
      "owner": "Platform Team",
      "expires_on": "2027-01-15"
    }
  ]
}
```

Never put private keys, passwords, tokens, or certificate secrets in the inventory.

## Usage

From the SpecTrail repository root:

```bash
python3 examples/pilot-cert-expiry/cert_expiry_watch.py \
  examples/pilot-cert-expiry/sample-inventory.json \
  --today 2026-12-26 --days 45
```

Options:

| Option | Meaning |
| --- | --- |
| `--days N` | Report certificates expiring within `N` days. Default: `30`. The threshold is inclusive. |
| `--today YYYY-MM-DD` | Use a fixed date instead of the system date. Useful for tests and repeatable reports. |
| `--format text` | Human-readable report. Default. |
| `--format json` | Machine-readable report with summary and findings. |

JSON output:

```bash
python3 examples/pilot-cert-expiry/cert_expiry_watch.py \
  examples/pilot-cert-expiry/sample-inventory.json \
  --today 2026-12-26 --days 45 --format json
```

## Exit codes

| Code | Meaning |
| --- | --- |
| `0` | No expired or expiring certificates found |
| `1` | One or more findings |
| `2` | Invalid input or usage |

The sample inventory contains findings for 2026-12-26 with a 45-day threshold, so the sample command exits `1`. That is expected and makes the tool usable as a CI or scheduled check.

## Tests

```bash
python3 -m unittest discover -s examples/pilot-cert-expiry/tests -v
```

## Limits

This pilot trusts the inventory dates. It does not probe live endpoints, parse certificates, send notifications, create tickets, or renew anything. Those features would need a new spec and a fresh risk review.
