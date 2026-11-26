#!/usr/bin/env python3
"""Validate Mark JSONL entries without third-party dependencies."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from collections import Counter
from pathlib import Path

ID_RE = re.compile(r"^(num|year|date|event|period|observance):[a-z0-9][a-z0-9._-]*$")
CLAIM_ID_RE = re.compile(
    r"^(num|year|date|event|period|observance):[a-z0-9][a-z0-9._-]*:"
    r"[a-z0-9][a-z0-9._-]*$"
)
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
YEAR_RE = re.compile(r"^-?\d{4}$")
MONTH_DAY_RE = re.compile(r"^\d{2}-\d{2}$")
FULL_DATE_RE = re.compile(r"^-?\d{4}-\d{2}-\d{2}$")
TAG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")

KINDS = {"number", "year", "date", "event", "period", "observance"}
FACETS = {
    "mathematics",
    "history",
    "culture",
    "science",
    "calendar",
    "technology",
    "arts",
    "language",
    "religion",
    "sport",
    "geography",
}
CONFIDENCE = {"verified", "consensus", "disputed"}
CALENDARS = {
    "gregorian",
    "julian",
    "chinese-lunisolar",
    "hijri",
    "mixed",
    "other",
}
PRECISIONS = {"year", "month-day", "day", "interval", "unknown"}
STATUSES = {"draft", "verified"}
ENTRY_KEYS = {
    "schema_version",
    "id",
    "kind",
    "canonical",
    "title",
    "summary",
    "temporal",
    "facets",
    "claims",
    "tags",
    "related",
    "status",
    "updated",
}
CLAIM_KEYS = {"id", "statement", "notes", "sources", "confidence"}
SOURCE_KEYS = {"url", "publisher", "title", "license", "accessed"}
TEMPORAL_KEYS = {"calendar", "start", "end", "precision", "timezone"}


class Validator:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.entry_ids: set[str] = set()
        self.claim_ids: set[str] = set()
        self.related_refs: list[tuple[str, str, int]] = []

    def error(self, path: Path, line: int, message: str) -> None:
        self.errors.append(f"{path}:{line}: {message}")

    def check_text(self, value: object, label: str, path: Path, line: int) -> None:
        if not isinstance(value, dict):
            self.error(path, line, f"{label} must be an object with a zh field")
            return
        if set(value) - {"zh", "en"}:
            self.error(path, line, f"{label} has unknown keys: {sorted(set(value) - {'zh', 'en'})}")
        for key in ("zh", "en"):
            if key in value and (not isinstance(value[key], str) or not value[key].strip()):
                self.error(path, line, f"{label}.{key} must be a non-empty string")
        if "zh" not in value:
            self.error(path, line, f"{label} is missing required zh text")

    def check_date(self, value: object, label: str, path: Path, line: int) -> None:
        if not isinstance(value, str) or not DATE_RE.fullmatch(value):
            self.error(path, line, f"{label} must be YYYY-MM-DD")
            return
        try:
            dt.date.fromisoformat(value)
        except ValueError:
            self.error(path, line, f"{label} is not a valid calendar date: {value}")

    def check_temporal(self, temporal: object, path: Path, line: int) -> None:
        if not isinstance(temporal, dict):
            self.error(path, line, "temporal must be an object")
            return
        unknown = set(temporal) - TEMPORAL_KEYS
        if unknown:
            self.error(path, line, f"temporal has unknown keys: {sorted(unknown)}")
        calendar = temporal.get("calendar")
        precision = temporal.get("precision")
        start = temporal.get("start")
        end = temporal.get("end")
        if calendar not in CALENDARS:
            self.error(path, line, f"invalid temporal.calendar: {calendar!r}")
        if precision not in PRECISIONS:
            self.error(path, line, f"invalid temporal.precision: {precision!r}")
        if not isinstance(start, str) or not start:
            self.error(path, line, "temporal.start must be a non-empty string")
            return
        if precision == "year" and not YEAR_RE.fullmatch(start):
            self.error(path, line, "year precision requires a YYYY start")
        elif precision == "month-day" and not MONTH_DAY_RE.fullmatch(start):
            self.error(path, line, "month-day precision requires an MM-DD start")
        elif precision == "day" and not FULL_DATE_RE.fullmatch(start):
            self.error(path, line, "day precision requires a YYYY-MM-DD start")
        elif precision == "interval" and not (
            YEAR_RE.fullmatch(start)
            or MONTH_DAY_RE.fullmatch(start)
            or FULL_DATE_RE.fullmatch(start)
        ):
            self.error(path, line, "interval start has an unsupported date format")

        if precision == "month-day":
            parts = start.split("-")
            if len(parts) == 2:
                try:
                    dt.date(2000, int(parts[0]), int(parts[1]))
                except ValueError:
                    self.error(path, line, f"invalid month-day: {start}")
        elif precision == "day" and FULL_DATE_RE.fullmatch(start) and not start.startswith("-"):
            try:
                dt.date.fromisoformat(start)
            except ValueError:
                self.error(path, line, f"invalid date: {start}")

        if precision == "interval":
            if not end:
                self.error(path, line, "interval precision requires an end value")
            elif not isinstance(end, str) or not (
                YEAR_RE.fullmatch(end)
                or MONTH_DAY_RE.fullmatch(end)
                or FULL_DATE_RE.fullmatch(end)
            ):
                self.error(path, line, "interval end has an unsupported date format")
        elif end is not None:
            self.error(path, line, "end is only allowed for interval precision")

    def check_source(self, source: object, path: Path, line: int) -> None:
        if not isinstance(source, dict):
            self.error(path, line, "source must be an object")
            return
        unknown = set(source) - SOURCE_KEYS
        if unknown:
            self.error(path, line, f"source has unknown keys: {sorted(unknown)}")
        url = source.get("url")
        if not isinstance(url, str) or not url.startswith("https://"):
            self.error(path, line, "source.url must start with https://")
        for key in ("publisher", "license"):
            value = source.get(key)
            if not isinstance(value, str) or not value.strip():
                self.error(path, line, f"source.{key} must be a non-empty string")
        if "title" in source and (
            not isinstance(source["title"], str) or not source["title"].strip()
        ):
            self.error(path, line, "source.title must be a non-empty string when present")
        self.check_date(source.get("accessed"), "source.accessed", path, line)

    def check_claim(self, claim: object, entry_id: str, path: Path, line: int) -> None:
        if not isinstance(claim, dict):
            self.error(path, line, "claim must be an object")
            return
        unknown = set(claim) - CLAIM_KEYS
        if unknown:
            self.error(path, line, f"claim has unknown keys: {sorted(unknown)}")
        claim_id = claim.get("id")
        if not isinstance(claim_id, str) or not CLAIM_ID_RE.fullmatch(claim_id):
            self.error(path, line, f"invalid claim id: {claim_id!r}")
        elif not claim_id.startswith(entry_id + ":"):
            self.error(path, line, f"claim id must start with {entry_id!r}: {claim_id!r}")
        elif claim_id in self.claim_ids:
            self.error(path, line, f"duplicate claim id: {claim_id}")
        else:
            self.claim_ids.add(claim_id)
        self.check_text(claim.get("statement"), "claim.statement", path, line)
        if "notes" in claim:
            self.check_text(claim["notes"], "claim.notes", path, line)
        if claim.get("confidence") not in CONFIDENCE:
            self.error(path, line, f"invalid confidence: {claim.get('confidence')!r}")
        sources = claim.get("sources")
        if not isinstance(sources, list) or not sources:
            self.error(path, line, "claim.sources must contain at least one source")
            return
        for source in sources:
            self.check_source(source, path, line)

    def check_entry(self, entry: object, path: Path, line: int) -> None:
        if not isinstance(entry, dict):
            self.error(path, line, "entry must be a JSON object")
            return
        unknown = set(entry) - ENTRY_KEYS
        if unknown:
            self.error(path, line, f"entry has unknown keys: {sorted(unknown)}")
        if entry.get("schema_version") != "0.1.0":
            self.error(path, line, "schema_version must be 0.1.0")
        entry_id = entry.get("id")
        if not isinstance(entry_id, str) or not ID_RE.fullmatch(entry_id):
            self.error(path, line, f"invalid entry id: {entry_id!r}")
            return
        if entry_id in self.entry_ids:
            self.error(path, line, f"duplicate entry id: {entry_id}")
            return
        self.entry_ids.add(entry_id)

        kind = entry.get("kind")
        if kind not in KINDS:
            self.error(path, line, f"invalid kind: {kind!r}")
        canonical = entry.get("canonical")
        if not isinstance(canonical, str) or not canonical.strip():
            self.error(path, line, "canonical must be a non-empty string")
        self.check_text(entry.get("title"), "title", path, line)
        self.check_text(entry.get("summary"), "summary", path, line)

        facets = entry.get("facets")
        if not isinstance(facets, list) or not facets:
            self.error(path, line, "facets must contain at least one value")
        else:
            if len(facets) != len(set(facets)):
                self.error(path, line, "facets must be unique")
            for facet in facets:
                if facet not in FACETS:
                    self.error(path, line, f"invalid facet: {facet!r}")

        if kind != "number" and "temporal" not in entry:
            self.error(path, line, "non-number entries require temporal")
        if "temporal" in entry:
            self.check_temporal(entry["temporal"], path, line)

        claims = entry.get("claims")
        if not isinstance(claims, list) or not claims:
            self.error(path, line, "claims must contain at least one claim")
        else:
            for claim in claims:
                self.check_claim(claim, entry_id, path, line)

        tags = entry.get("tags")
        if not isinstance(tags, list) or not tags:
            self.error(path, line, "tags must contain at least one tag")
        else:
            if len(tags) != len(set(tags)):
                self.error(path, line, "tags must be unique")
            for tag in tags:
                if not isinstance(tag, str) or not TAG_RE.fullmatch(tag):
                    self.error(path, line, f"invalid tag: {tag!r}")

        related = entry.get("related")
        if related is not None:
            if not isinstance(related, list):
                self.error(path, line, "related must be an array")
            else:
                if len(related) != len(set(related)):
                    self.error(path, line, "related must be unique")
                for target in related:
                    if not isinstance(target, str) or not ID_RE.fullmatch(target):
                        self.error(path, line, f"invalid related id: {target!r}")
                    elif target == entry_id:
                        self.error(path, line, "entry cannot relate to itself")
                    else:
                        self.related_refs.append((entry_id, target, line))

        if entry.get("status") not in STATUSES:
            self.error(path, line, f"invalid status: {entry.get('status')!r}")
        self.check_date(entry.get("updated"), "updated", path, line)

    def check_related_refs(self) -> None:
        for source, target, line in self.related_refs:
            if target not in self.entry_ids:
                self.error(Path("<related>"), line, f"{source} points to missing {target}")


def validate_file(path: Path, validator: Validator) -> int:
    count = 0
    with path.open("r", encoding="utf-8") as handle:
        for line_no, raw in enumerate(handle, start=1):
            if not raw.strip():
                validator.error(path, line_no, "blank lines are not allowed in JSONL")
                continue
            try:
                entry = json.loads(raw)
            except json.JSONDecodeError as exc:
                validator.error(path, line_no, f"invalid JSON: {exc}")
                continue
            validator.check_entry(entry, path, line_no)
            count += 1
    return count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "files",
        nargs="*",
        type=Path,
        default=[Path("data/seed.jsonl")],
        help="JSONL files to validate (default: data/seed.jsonl)",
    )
    args = parser.parse_args()
    validator = Validator()
    total = 0
    for path in args.files:
        if not path.exists():
            validator.error(path, 0, "file does not exist")
            continue
        total += validate_file(path, validator)
    validator.check_related_refs()

    if validator.errors:
        for error in validator.errors:
            print(error, file=sys.stderr)
        print(f"\n{len(validator.errors)} error(s) in {total} entr(y/ies)", file=sys.stderr)
        return 1

    print(f"OK: {total} entries validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
