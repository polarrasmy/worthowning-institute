#!/usr/bin/env python3
"""Validate WorthOwning static routes and the pre-evidence editorial boundary."""

from __future__ import annotations

import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
EVIDENCE_TEMPLATE = ROOT / "docs" / "EVIDENCE_APPENDIX_TEMPLATE.md"
BANNED_CLAIMS = {
    r"\b91\.6\b": "unpublished YETI score",
    r"\b89\.2\b": "unpublished Owala score",
    r"\b86\.9\b": "unpublished ThermoFlask score",
    r"\bwinner\s+2026\b": "unpublished winner",
    r"\btwelve everyday essentials\.\s*one winner each\b": "unsupported winner roadmap claim",
    r"\bwe tested\b": "completed-test claim",
    r"\bresearch-based (?:scores?|winner|Worth Score)": "unpublished research score",
    r"\bverified owner reviews\b": "unpublished review dataset",
    r"\bproven reviews\s*\+\s*real owner feedback\b": "unsupported review-track-record claim",
    r"\bavailable and practical to own anywhere\b": "unsupported availability claim",
    r"\bpublish every raw\b": "unpublished raw-data claim",
    r"\bproducts are tested and ranked independently\b": "unpublished independent ranking",
    r"YOURTAG-20": "placeholder affiliate tag",
    r"you(?:'|’)re on the founding list": "non-functional waitlist confirmation",
}


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.duplicate_ids: set[str] = set()
        self.hrefs: list[str] = []
        self.has_title = False
        self.has_viewport = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        element_id = values.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicate_ids.add(element_id)
            self.ids.add(element_id)
        if tag == "a" and values.get("href"):
            self.hrefs.append(values["href"] or "")
        if tag == "title":
            self.has_title = True
        if tag == "meta" and values.get("name", "").lower() == "viewport":
            self.has_viewport = True


def main() -> int:
    errors: list[str] = []
    pages = sorted(ROOT.glob("*.html"))
    parsed: dict[Path, PageParser] = {}

    if not EVIDENCE_TEMPLATE.is_file():
        errors.append("missing docs/EVIDENCE_APPENDIX_TEMPLATE.md")
    else:
        template = EVIDENCE_TEMPLATE.read_text(encoding="utf-8")
        required_sections = (
            "## Cohort and acquisition provenance",
            "## Commercial and editorial disclosure",
            "## Environment and instruments",
            "## Locked procedures",
            "## Raw measurements",
            "## Deviations and excluded readings",
            "## Score calculation",
            "## Limitations",
            "## Media and source ledger",
            "## Verification and publication gate",
        )
        for section in required_sections:
            if section not in template:
                errors.append(f"evidence template missing section: {section}")

    for page in pages:
        source = page.read_text(encoding="utf-8")
        parser = PageParser()
        parser.feed(source)
        parsed[page] = parser

        if not parser.has_title:
            errors.append(f"{page.name}: missing title")
        if not parser.has_viewport:
            errors.append(f"{page.name}: missing viewport meta")
        if parser.duplicate_ids:
            errors.append(f"{page.name}: duplicate ids: {', '.join(sorted(parser.duplicate_ids))}")

        for pattern, label in BANNED_CLAIMS.items():
            if re.search(pattern, source, re.IGNORECASE):
                errors.append(f"{page.name}: {label}")

    for page, parser in parsed.items():
        for href in parser.hrefs:
            parts = urlsplit(href)
            if "amazon." in parts.netloc.lower():
                errors.append(f"{page.name}: premature commerce link {href}")
                continue
            if parts.scheme or parts.netloc or href.startswith(("mailto:", "tel:", "data:")):
                continue
            target_name = unquote(parts.path) or page.name
            target = (ROOT / target_name).resolve()
            if ROOT not in target.parents and target != ROOT:
                errors.append(f"{page.name}: unsafe local link {href}")
                continue
            if not target.is_file():
                errors.append(f"{page.name}: missing local link {href}")
                continue
            if parts.fragment:
                target_parser = parsed.get(target)
                if target_parser and parts.fragment not in target_parser.ids:
                    errors.append(f"{page.name}: missing fragment target {href}")

    if errors:
        print(f"WorthOwning check failed with {len(errors)} error(s):")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"WorthOwning check passed: {len(pages)} pages, local links, metadata, IDs, and preview claims are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
