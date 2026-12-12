import argparse
import json
import re
import tempfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


PROFILE_URL = "https://github.com/TetewHeroez"
OUTPUT = Path(__file__).resolve().parents[1] / "_data" / "github_pins.json"
REPOSITORY_PATH = re.compile(r"/([A-Za-z0-9-]+)/([A-Za-z0-9_.-]+)")
PIN_TARGETS = {"PINNED_REPO", "PINNED_GIST"}
POPULAR_HEADINGS = {"Popular repositories", "Popular repositories Loading"}


class ProfilePins(HTMLParser):
    def __init__(self):
        super().__init__()
        self.section_depth = 0
        self.section_closed = False
        self.heading = []
        self.in_heading = False
        self.in_list = False
        self.list_closed = False
        self.card = None
        self.field = None
        self.cards = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        classes = attributes.get("class", "").split()
        if not self.section_depth:
            if tag == "div" and "js-pinned-items-reorder-container" in classes:
                if self.section_closed:
                    raise ValueError("Found multiple pinned-items sections")
                self.section_depth = 1
            return

        if tag == "div":
            self.section_depth += 1
        if tag == "h2" and not self.heading:
            self.in_heading = True
        if tag == "ol" and ("js-pinned-items-reorder-list" in classes or clean_text(self.heading) in POPULAR_HEADINGS):
            self.in_list = True
        if tag == "li" and self.in_list and clean_text(self.heading) not in POPULAR_HEADINGS:
            if self.card is not None:
                raise ValueError("Unclosed pin card")
            if "pinned-item-list-item" not in classes:
                raise ValueError("Unrecognized card in the Pinned list")
            self.card = {"kind": None, "href": None, "description": [], "language": [], "is_fork": False}
        if self.card is None:
            return

        if tag == "div" and "Box" in classes and "fork" in classes:
            self.card["is_fork"] = True
        if tag == "p" and "pinned-item-desc" in classes:
            self.field = (tag, "description")
        if tag == "span" and attributes.get("itemprop") == "programmingLanguage":
            self.field = (tag, "language")
        if tag == "a" and "data-hydro-click" in attributes:
            target = json.loads(attributes["data-hydro-click"]).get("payload", {}).get("target")
            if target in PIN_TARGETS:
                if self.card["kind"] is not None:
                    raise ValueError("Found multiple pin links in one card")
                self.card["kind"] = target
                self.card["href"] = attributes.get("href")

    def handle_endtag(self, tag):
        if not self.section_depth:
            return
        if tag == "h2":
            self.in_heading = False
        if self.field and tag == self.field[0]:
            self.field = None
        if tag == "li" and self.card is not None:
            self.cards.append(self.card)
            self.card = None
        if tag == "ol" and self.in_list:
            self.in_list = False
            self.list_closed = True
        if tag == "div":
            self.section_depth -= 1
            self.section_closed = self.section_depth == 0

    def handle_data(self, data):
        if self.in_heading:
            self.heading.append(data)
        if self.field and self.card is not None:
            self.card[self.field[1]].append(data)

    def repositories(self):
        heading = clean_text(self.heading)
        if not self.section_closed or not self.list_closed or self.card is not None:
            raise ValueError("GitHub profile is missing a complete repository list")
        if heading in POPULAR_HEADINGS:
            return []
        if heading not in {"Pinned", "Pinned Loading"} or not self.cards:
            raise ValueError("GitHub profile is missing a recognizable Pinned list")

        repositories = []
        seen = set()
        for card in self.cards:
            if card["kind"] == "PINNED_GIST":
                continue
            if card["kind"] != "PINNED_REPO" or not card["href"]:
                raise ValueError("Pin card has no recognizable repository or gist link")

            parts = urlsplit(card["href"])
            if (
                (parts.scheme, parts.netloc) not in {("", ""), ("https", "github.com")}
                or parts.query
                or parts.fragment
            ):
                raise ValueError("Pin link is not a canonical GitHub repository URL")
            match = REPOSITORY_PATH.fullmatch(parts.path)
            if not match or match[2] in {".", ".."}:
                raise ValueError("Pin link is missing a valid repository owner or name")
            full_name = f"{match[1]}/{match[2]}"
            if full_name.lower() in seen:
                raise ValueError(f"Duplicate repository in Pinned list: {full_name}")
            seen.add(full_name.lower())
            record = {
                "full_name": full_name,
                "name": match[2],
                "url": f"https://github.com/{full_name}",
                "description": clean_text(card["description"]),
                "is_fork": card["is_fork"],
            }
            language = clean_text(card["language"])
            if language:
                record["language"] = language
            repositories.append(record)
        return repositories


def clean_text(parts):
    return " ".join("".join(parts).split())


def fetch_profile():
    request = Request(PROFILE_URL, headers={"Accept-Language": "en-US", "User-Agent": "Academic Pages Pin Sync"})
    with urlopen(request, timeout=25) as response:
        if response.geturl().rstrip("/").lower() != PROFILE_URL.lower():
            raise ValueError("GitHub redirected the profile request to an unexpected URL")
        if response.headers.get_content_type() != "text/html":
            raise ValueError("GitHub profile response is not HTML")
        return response.read().decode("utf-8")


def write_snapshot(path, repositories):
    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, mode="w", encoding="utf-8", newline="\n", delete=False) as file:
            temporary_path = Path(file.name)
            json.dump(repositories, file, ensure_ascii=False, indent=2)
            file.write("\n")
        temporary_path.replace(path)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description="Sync public pinned GitHub repositories for the portfolio.")
    parser.add_argument("--html", type=Path, help="Read a saved GitHub profile instead of fetching it.")
    parser.add_argument("--output", type=Path, default=OUTPUT, help="Location of the JSON snapshot.")
    args = parser.parse_args()

    try:
        profile = ProfilePins()
        profile.feed(args.html.read_text(encoding="utf-8") if args.html else fetch_profile())
        profile.close()
        repositories = profile.repositories()
        write_snapshot(args.output, repositories)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Could not sync GitHub pins: {error}\n")
    print(f"Synced {len(repositories)} pinned GitHub repositories.")


if __name__ == "__main__":
    main()
