#!/usr/bin/env python3
"""Validate machine-readable source references in a generated note."""

from __future__ import annotations

import argparse
from html.parser import HTMLParser
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

from inventory_materials import sha256_file


LATEX_CITATION = re.compile(
    r"\\(?P<kind>source|assess)ref\s*\{(?P<id>[^{}]+)\}\s*\{(?P<locator>[^{}]+)\}"
)
MARKDOWN_CITATION = re.compile(
    r"\[(?P<kind>source|assessment):(?P<id>[^|\]]+)\|(?P<locator>[^\]]+)\]"
)
PLACEHOLDER_LOCATOR = re.compile(
    r"\b(?:TODO|TBD)\b|[<>\[\]]|^(?:unknown|source id|locator|example|e\.g\.|[?？]+)$"
    r"|\b(?:p|pp|page|pages)\.?\s*[?？]+$",
    re.I,
)


def locator_is_placeholder(locator: str) -> bool:
    """Reject unresolved slots without rejecting real locators such as Example 3.2."""
    return not locator.strip() or bool(PLACEHOLDER_LOCATOR.search(locator.strip()))


def load_inventory(path: Path) -> tuple[dict[str, dict[str, Any]], list[str]]:
    if path.suffix.lower() == ".csv":
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
        materials = []
        for position, row in enumerate(rows, 1):
            item = dict(row)
            item["id"] = str(row.get("id") or f"S{position:03d}")
            item["path"] = str(row.get("path") or row.get("file") or row.get("filename") or "")
            materials.append(item)
    else:
        raw = json.loads(path.read_text(encoding="utf-8"))
        materials = raw.get("materials")
        if not isinstance(materials, list):
            raise ValueError("JSON inventory must contain a materials list")
    index: dict[str, dict[str, Any]] = {}
    errors: list[str] = []
    for position, item in enumerate(materials, 1):
        if not isinstance(item, dict):
            errors.append(f"inventory item {position} is not an object")
            continue
        identifier = str(item.get("id", "")).strip()
        if not identifier:
            errors.append(f"inventory item {position} has no id")
        elif identifier in index:
            errors.append(f"duplicate inventory id {identifier}")
        else:
            index[identifier] = item
    return index, errors


def check_source_files(
    inventory: dict[str, dict[str, Any]],
    citations: list[dict[str, str]],
    materials_root: Path | None,
) -> tuple[dict[str, str] | None, list[str]]:
    """Check each cited local file once. Legacy inventories can only verify paths."""
    if materials_root is None:
        return None, []
    checks: dict[str, str] = {}
    errors: list[str] = []
    root = materials_root.resolve()
    for identifier in sorted({ref["id"] for ref in citations} & inventory.keys()):
        item = inventory[identifier]
        relative = item.get("path")
        if not isinstance(relative, str) or not relative or Path(relative).is_absolute():
            checks[identifier] = "invalid-path"
            errors.append(f"inventory source {identifier} must have a relative path under the materials root")
            continue
        try:
            target = (root / relative).resolve()
            if not target.is_relative_to(root) or not target.is_file():
                checks[identifier] = "missing"
                errors.append(f"inventory source {identifier} is missing under the materials root")
                continue
            expected = item.get("sha256")
            if expected is None or expected == "":
                checks[identifier] = "path-only"
            elif not isinstance(expected, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", expected.strip()):
                checks[identifier] = "invalid-sha256"
                errors.append(f"invalid inventory SHA-256 for {identifier}")
            elif sha256_file(target) != expected.strip().lower():
                checks[identifier] = "changed"
                errors.append(f"SHA-256 mismatch for {identifier}: confirm the edition and review affected citations")
            else:
                checks[identifier] = "sha256"
        except (OSError, RuntimeError, ValueError) as exc:
            checks[identifier] = "unreadable"
            errors.append(f"cannot verify inventory source {identifier}: {exc}")
    return checks, errors


def find_citations(text: str, suffix: str) -> list[dict[str, str]]:
    if suffix.lower() in {".html", ".htm"}:
        parser = HTMLCitations(text)
        parser.feed(text)
        parser.close()
        return parser.citations
    pattern = LATEX_CITATION if suffix.lower() == ".tex" else MARKDOWN_CITATION
    citations: list[dict[str, str]] = []
    for match in pattern.finditer(text):
        kind = match.group("kind")
        if kind == "assess":
            kind = "assessment"
        citations.append(
            {
                "kind": kind,
                "id": match.group("id").strip(),
                "locator": match.group("locator").strip(),
                "offset": str(match.start()),
            }
        )
    return citations


class HTMLCitations(HTMLParser):
    """Find visible text-node citations, preserving approximate original source offsets."""

    def __init__(self, text: str):
        super().__init__(convert_charrefs=True)
        self.hidden = 0
        self.citations: list[dict[str, str]] = []
        self.lines = text.splitlines(keepends=True)

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "template"}:
            self.hidden += 1

    def handle_endtag(self, tag):
        if tag in {"script", "style", "template"} and self.hidden:
            self.hidden -= 1

    def handle_data(self, data):
        if self.hidden:
            return
        line, column = self.getpos()
        base = sum(map(len, self.lines[:line - 1])) + column
        for citation in find_citations(data, ".md"):
            citation["offset"] = str(base + int(citation["offset"]))
            self.citations.append(citation)


def evidence_sections(text: str) -> dict[str, list[dict[str, str]]]:
    """Read a private Markdown map keyed by exact note/question anchors."""
    sections: dict[str, list[dict[str, str]]] = {}
    headings = list(re.finditer(r"^## ([A-Za-z][A-Za-z0-9_.:-]*)\s*$", text, re.M))
    for index, heading in enumerate(headings):
        identifier = heading.group(1)
        if identifier in sections:
            raise ValueError(f"duplicate evidence anchor: {identifier}")
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
        sections[identifier] = find_citations(text[heading.end():end], ".md")
    return sections


def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("note", type=Path, help="generated .tex, .md or .html note")
    parser.add_argument("--inventory", type=Path, required=True)
    parser.add_argument("--evidence", type=Path, help="private Markdown claim-to-source companion for citation-free body text")
    parser.add_argument("--materials-root", type=Path, help="verify cited paths and available inventory SHA-256 digests")
    parser.add_argument("--allow-empty", action="store_true", help="allow a note with no source references")
    parser.add_argument("--report", type=Path, help="write a JSON validation report")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        note_bytes = args.note.read_bytes()
        text = note_bytes.decode("utf-8")
        inventory, errors = load_inventory(args.inventory)
        evidence_bytes = args.evidence.read_bytes() if args.evidence else b""
        evidence_text = evidence_bytes.decode("utf-8")
    except (OSError, UnicodeError, ValueError, json.JSONDecodeError, csv.Error) as exc:
        print(f"validation setup error: {exc}", file=sys.stderr)
        return 2

    citations = find_citations(text, args.note.suffix)
    inline_count = len(citations)
    evidence_citations = find_citations(evidence_text, ".md")
    citations.extend(evidence_citations)
    if not citations and not args.allow_empty:
        errors.append("note and evidence companion contain no machine-readable source references")

    for index, citation in enumerate(citations):
        is_evidence = index >= inline_count
        document = evidence_text if is_evidence else text
        location = line_number(document, int(citation["offset"]))
        label = "evidence" if is_evidence else "note"
        identifier = citation["id"]
        locator = citation["locator"]
        if identifier not in inventory:
            errors.append(f"{label} line {location}: unknown source id {identifier}")
        if locator_is_placeholder(locator):
            errors.append(f"{label} line {location}: unresolved or empty locator for {identifier}")

    file_checks, file_errors = check_source_files(inventory, citations, args.materials_root)
    errors.extend(file_errors)

    report = {
        "schema_version": 1,
        "note": str(args.note.resolve()),
        "inventory": str(args.inventory.resolve()),
        "status": "pass" if not errors else "fail",
        "citation_count": len(citations),
        "inline_citation_count": inline_count,
        "source_file_checks": file_checks,
        "note_sha256": hashlib.sha256(note_bytes).hexdigest(),
        "evidence": str(args.evidence.resolve()) if args.evidence else None,
        "evidence_sha256": hashlib.sha256(evidence_bytes).hexdigest() if args.evidence else None,
        "source_ids": sorted({citation["id"] for citation in citations}),
        "errors": errors,
        "scope_note": (
            "Checks citation syntax and source IDs. With --materials-root, sha256 verifies file "
            "contents and path-only checks existence. Claim support requires a separate review."
        ),
    }
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    for error in errors:
        print(f"ERROR {error}", file=sys.stderr)
    print(
        f"citations: status={report['status']} count={len(citations)} "
        f"unique_sources={len(report['source_ids'])}"
    )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
