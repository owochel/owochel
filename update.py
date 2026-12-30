"""Refresh the expandable index in README.md. Run with Python 3 and gh."""
import json
import re
import subprocess
from html import escape
from pathlib import Path

OWNER = "owochel"
# Featured above the directory. Keep the feature text and its links hand-edited.
FEATURED = {"stanchion", "mistmaker", "machinescent"}
START, END = "<!-- directory:start -->", "<!-- directory:end -->"
# First matching topic wins for new public repositories.
TOPICS = {
    "Robotics": {"robotics", "robot", "omniwheel", "motor-control", "ros2", "mechatronics"},
    "Physical computing": {"physical-computing", "arduino", "hardware", "open-source-hardware",
                           "pcb-design", "olfaction", "scent", "esp32", "electronics"},
    "Creative coding & games": {"creative-coding", "game", "games", "tic-80", "processing"},
    "Teaching & coursework": {"teaching", "education", "coursework", "course"},
    "Web projects": {"web", "web-design", "website", "design"},
    "Other experiments": set(),
}
# Each entry gives a title, short description and optional link label for GitHub Pages.
PROJECTS = {
    "Physical computing": {
        "ScentMapping": ("Scent Mapping", "Collecting the words people use to describe smells"),
        "HeadsUpDispaly": ("Heads Up Display", "A wearable display that lights up when I have an idea"),
    },
    "Creative coding & games": {
        "10PRINT": ("10 PRINT", "An interactive color variation on the classic maze generator", "Try it"),
        "Turing-Machine-Simulator": ("Turing Machine Simulator", "A Turing machine in TIC-80", "Run it"),
        "l-enfer-c-est-les-autres": ("L’enfer, c’est les autres", "A Processing game set inside a spinning box"),
        "JOURNEY-TO-THE-WEST": ("Journey to the West", "A VBA adaptation of The Oregon Trail"),
        "pitfall": ("Pitfall!", "A TIC-80 remake of the Atari game", "Play"),
        "quarantine": ("Quarantine", "A game written in Lua", "Play"),
        "helloworld": ("Hello World", "A room for the Hello World character", "Explore"),
    },
    "Teaching & coursework": {
        "opencall": ("Open Call", "NYU Tisch Interactive Media Arts", "Course site"),
        "DanceOnE-Textbook": ("danceON", "An introduction to dance and code", "Textbook"),
        "light": ("Light and Interactivity", "My journal for Tom Igoe’s class", "Read"),
        "ReadingNWritingElectronicTexts": ("Reading and Writing Electronic Text", "Notebooks from Allison Parrish’s course"),
        "lightandinteractivity": ("GitHub Pages", "A site setup exercise"),
    },
    "Web projects": {
        "vendingGiftCard": ("vending shuang", "Five versions of myself for sale as gift cards"),
        "clean": ("Clean", "A website about the contents of my bag"),
        "invitation": ("Senior Thesis Show", "An interactive invitation", "View"),
        "weddingInivitation": ("Wedding Invitation", "A web invitation styled with CSS"),
        "RE-FEST": ("RE-FEST", "Festival assets"),
    },
}


def plain(text):
    text = " ".join((text or "").split())
    short = text[:120] + ("…" if len(text) > 120 else "")
    return re.sub(r"([\\*_`~\[\]|])", r"\\\1", escape(short))


def directory(repos):
    sections = {group: [] for group in TOPICS}
    catalog = {name: (group, row) for group, rows in PROJECTS.items() for name, row in rows.items()}
    rank = {name: i for i, name in enumerate(catalog)}
    for repo in sorted(repos, key=lambda r: (rank.get(r["name"], len(rank)), r["name"].lower())):
        name = repo["name"]
        if (repo["owner"]["login"] != OWNER or repo["visibility"] != "public"
                or repo["fork"] or name.lower() in FEATURED | {OWNER}
                or (name == "vending" and not repo["size"])):
            continue
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", name):
            raise ValueError(name)
        if name in catalog:
            group, (title, detail, *link) = catalog[name]
        else:
            tags = set(repo.get("topics") or [])
            group = next((g for g, topics in TOPICS.items() if tags & topics), "Other experiments")
            title = plain(name)
            detail = plain(repo.get("description") or repo.get("language"))
            link = []
        line = f"- [{title}](https://github.com/{OWNER}/{name})"
        if detail:
            line += " — " + detail
        if link and repo.get("has_pages"):
            line += f" · [{link[0]}](https://{OWNER}.github.io/{name}/)"
        if name == "vendingGiftCard":
            line += " · [Visit](https://main--vendingshuang.netlify.app/)"
        sections[group].append(line)
    blocks = []
    for group, lines in sections.items():
        if lines:
            heading = f"<summary><strong>{escape(group)}</strong> ({len(lines)})</summary>"
            blocks.append("<details>\n" + heading + "\n\n" + "\n".join(lines) + "\n\n</details>")
    if not blocks:
        raise ValueError("No public projects returned. Keeping the existing index.")
    return "\n\n".join(blocks)


def refresh(path, repos):
    text = path.read_text(encoding="utf-8")
    before, tail = text.split(START)
    _, after = tail.split(END)
    path.write_text(before + START + "\n\n" + directory(repos) + "\n\n" + END + after, encoding="utf-8")


if __name__ == "__main__":
    pages = json.loads(subprocess.check_output([
        "gh", "api", "--paginate", "--slurp", f"users/{OWNER}/repos?per_page=100&type=owner"
    ]))
    refresh(Path(__file__).with_name("README.md"), [r for page in pages for r in page])
