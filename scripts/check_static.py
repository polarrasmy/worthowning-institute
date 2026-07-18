#!/usr/bin/env python3
"""Zero-dependency integrity checks for the WorthOwning static site."""

from __future__ import annotations

import http.server
import re
import threading
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.refs: list[tuple[str, str, dict[str, str | None]]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        for attribute in ("href", "src"):
            if values.get(attribute):
                self.refs.append((tag, values[attribute] or "", values))


def check() -> list[str]:
    errors: list[str] = []
    pages = sorted(ROOT.glob("*.html"))
    if not pages:
        return ["no HTML pages found"]

    for page in pages:
        source = page.read_text(encoding="utf-8")
        if not re.search(r'<html[^>]+lang="[^"]+"', source, re.IGNORECASE):
            errors.append(f"{page.name}: missing html lang")
        if 'name="viewport"' not in source:
            errors.append(f"{page.name}: missing viewport metadata")
        if not re.search(r"<title>\s*\S", source, re.IGNORECASE):
            errors.append(f"{page.name}: missing title")
        if "YOURTAG" in source.upper():
            errors.append(f"{page.name}: contains an affiliate-tag placeholder")

        parser = PageParser()
        parser.feed(source)
        for tag, url, attrs in parser.refs:
            parts = urlsplit(url)
            if parts.scheme in ("http", "https"):
                if tag == "a" and attrs.get("target") == "_blank":
                    rel = set((attrs.get("rel") or "").split())
                    if "noopener" not in rel:
                        errors.append(f"{page.name}: external target=_blank link lacks noopener: {url}")
                continue
            if parts.scheme or parts.netloc or url.startswith(("#", "mailto:", "tel:", "data:")):
                continue
            target = ROOT / parts.path
            if parts.path and not target.exists():
                errors.append(f"{page.name}: missing local {tag} target: {url}")

    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args: object, **kwargs: object) -> None:
            super().__init__(*args, directory=str(ROOT), **kwargs)

        def log_message(self, _format: str, *_args: object) -> None:
            pass

    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), QuietHandler) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f"http://127.0.0.1:{server.server_port}/"
            for page in pages:
                try:
                    with urllib.request.urlopen(base + page.name, timeout=5) as response:
                        if response.status != 200 or not response.read():
                            errors.append(f"{page.name}: unhealthy HTTP response")
                except (urllib.error.URLError, TimeoutError) as exc:
                    errors.append(f"{page.name}: HTTP request failed: {exc}")
        finally:
            server.shutdown()
            thread.join(timeout=5)

    return errors


def main() -> int:
    errors = check()
    if errors:
        print(f"Static check failed with {len(errors)} error(s):")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Static check passed: metadata, links, placeholders, and HTTP routes are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
