#!/usr/bin/env python3
"""Safely compact repeated generic core-module checklists into canonical standards.

Dry-run by default. Use --apply to replace only the exact, fingerprinted generic
DDD/Laravel/security section. Capability-specific sections and source evidence are
left untouched. Review the printed paths and diff before committing.
"""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
START = "## Domain-driven implementation plan"
END = "## Public boundary and adapters"
REQUIRED = (
    "Model the capability with small aggregates, entities, value objects, enums, domain services",
    "Use PHP 8.5 strict types, PSR-compatible names, constructor injection",
    "Apply policies consistently to HTTP, UI, console, queue, export, search, notification, and bulk paths",
    "Treat imports, files, webhooks, provider responses, and user input as untrusted",
)
REPLACEMENT = """## Shared implementation standards

Reusable domain-driven design, Laravel, persistence, authorization, tenancy, security, testing, observability, and release requirements are defined in the [module architecture](../../../architecture/MODULES.md) and the [engineering standards](../../../standards/README.md).

This module document is reserved for capability-specific aggregates, schemas, invariants, lifecycle transitions, commands, queries, events, integration contracts, and observed source evidence. Mark unverified design as proposed; do not infer implementation from a feature name.
"""


def compact_candidate(text: str) -> tuple[str | None, str]:
    start = text.find(START)
    end = text.find(END, start + len(START)) if start >= 0 else -1
    if start < 0 or end < 0:
        return None, "missing section boundary"
    block = text[start:end]
    headings = re.findall(r"^## .+$", block, re.M)
    bullets = re.findall(r"^- ", block, re.M)
    if len(headings) != 3 or len(bullets) != 9 or "|" in block:
        return None, "section is not the exact generic checklist shape"
    if not all(phrase in block for phrase in REQUIRED):
        return None, "generic checklist fingerprint does not match"
    updated = text[:start] + REPLACEMENT + text[end:]
    return updated, "matched"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="write matching replacements (default is dry-run)")
    parser.add_argument("--projects", type=Path, default=ROOT / "projects", help="projects directory")
    args = parser.parse_args()
    matched, skipped, changed = 0, 0, 0
    for layer in ("core", "api"):
        for path in sorted(args.projects.glob(f"*/{layer}/*.md")):
            if path.name == "README.md":
                continue
            original = path.read_text(encoding="utf-8")
            updated, reason = compact_candidate(original)
            if updated is None:
                skipped += 1
                continue
            matched += 1
            print(f"{'UPDATED' if args.apply else 'WOULD UPDATE'} {path.relative_to(ROOT)}")
            if args.apply:
                path.write_text(updated, encoding="utf-8")
                changed += 1
    print(f"Matched {matched}; skipped {skipped}; written {changed}.")
    if not args.apply:
        print("Dry-run only. Review the list, then rerun with --apply and inspect the resulting diff.")


if __name__ == "__main__":
    main()
