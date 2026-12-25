#!/usr/bin/env python3
"""Add the GoatCounter visitor counter to every HTML page that lacks it."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
MARKER = "stefanoviel.goatcounter.com/count"
SNIPPET = '''    <script data-goatcounter="https://stefanoviel.goatcounter.com/count"
        async src="//gc.zgo.at/count.js"></script>
'''


def add_counter(html: str) -> str:
    # Files without an <html> tag are fragments or site-verification files.
    if MARKER in html or not re.search(r"<html\b", html, re.IGNORECASE):
        return html
    closing = list(re.finditer(r"[ \t]*</body\s*>", html, re.IGNORECASE))
    if closing:
        position = closing[-1].start()
        before, after = html[:position], html[position:]
        if not before.endswith("\n"):
            before += "\n"
        return before + SNIPPET + after
    return html.rstrip("\n") + "\n" + SNIPPET


def main() -> None:
    for path in sorted(ROOT.rglob("*.html")):
        if ".git" in path.relative_to(ROOT).parts:
            continue
        html = path.read_bytes().decode("utf-8")
        updated = add_counter(html)
        if updated != html:
            path.write_bytes(updated.encode("utf-8"))
            print(f"Added the counter to {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
