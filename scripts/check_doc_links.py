"""Check local destinations in the repository's GitHub-flavored Markdown."""

import subprocess
import sys
from functools import cache
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_FORMAT = "gfm+yaml_metadata_block"


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.links = []
        self.anchors = set()
        self.feed(html)

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        self.links.extend(attrs[key] for key in ("href", "src") if attrs.get(key))
        if attrs.get("id"):
            self.anchors.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.anchors.add(attrs["name"])


@cache
def read_page(path):
    if path.suffix.lower() == ".md":
        html = subprocess.check_output(
            ["pandoc", f"--from={MARKDOWN_FORMAT}", "--to=html", str(path)],
            text=True,
            encoding="utf-8",
        )
    else:
        html = path.read_text(encoding="utf-8")
    return Page(html)


def check_links():
    names = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "*.md"],
        cwd=ROOT,
        text=True,
        encoding="utf-8",
    )
    sources = [ROOT / name for name in sorted(set(names.split("\0")) - {""})]
    count = 0
    errors = []

    for page in sources:
        if not page.is_file():
            continue
        for link in read_page(page).links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            count += 1
            target = (page.parent / unquote(url.path)).resolve() if url.path else page
            location = f"{page.relative_to(ROOT)} -> {link}"
            if not target.is_relative_to(ROOT):
                errors.append(f"{location} (target outside the repository)")
            elif not target.exists():
                errors.append(f"{location} (missing target)")
            elif url.fragment and target.suffix.lower() in {".md", ".html", ".htm"}:
                if unquote(url.fragment) not in read_page(target).anchors:
                    errors.append(f"{location} (missing anchor)")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        print(f"{len(errors)} broken local links out of {count} checked.", file=sys.stderr)
        return 1

    print(f"{count} local documentation links checked.")
    return 0


if __name__ == "__main__":
    sys.exit(check_links())
