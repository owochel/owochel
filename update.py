"""Refresh the expandable index in README.md. Run with Python 3 and gh."""
import json
import re
import subprocess
from html import escape
from pathlib import Path

OWNER = "owochel"
# Featured above the directory. Keep the feature text and its links hand-edited.
FEATURED = {"stanchion", "mistmaker", "opencall", "vendinggiftcard"}
START, END = "<!-- directory:start -->", "<!-- directory:end -->"
# First matching topic wins for new public repositories.
TOPICS = {
    "Web projects": {"web", "web-design", "website", "web-app", "nextjs", "react", "django", "leaflet"},
    "Robotics": {"robotics", "robot", "omniwheel", "motor-control", "ros2", "mechatronics"},
    "Physical computing": {"physical-computing", "arduino", "hardware", "open-source-hardware",
                           "pcb-design", "olfaction", "scent", "esp32", "electronics"},
    "Creative coding & games": {"creative-coding", "game", "games", "tic-80", "processing"},
    "Teaching & coursework": {"teaching", "education", "coursework", "course"},
    "Other experiments": set(),
}
# Each entry gives a title, short description and optional link label for GitHub Pages.
PROJECTS = {
    "Physical computing": {
        "MachineScent": ("Machine Scent", "Desktop activity triggers a scent diffuser"),
        "HeadsUpDispaly": ("Heads Up Display", "Wearable idea indicator"),
    },
    "Creative coding & games": {
        "10PRINT": ("10 PRINT", "Generative mazes in Lua", "Try it"),
        "Turing-Machine-Simulator": ("Turing Machine Simulator", "Interactive computing model in TIC-80", "Run it"),
        "l-enfer-c-est-les-autres": ("L’enfer, c’est les autres", "3D arcade game in Processing"),
        "JOURNEY-TO-THE-WEST": ("Journey to the West", "The Oregon Trail reimagined in VBA"),
        "pitfall": ("Pitfall!", "TIC-80 remake", "Play"),
        "quarantine": ("Quarantine", "Lua game", "Play"),
        "helloworld": ("Hello World", "Virtual room in TIC-80", "Explore"),
    },
    "Teaching & coursework": {
        "DanceOnE-Textbook": ("danceON", "Dance and creative coding in Quarto", "Textbook"),
        "light": ("Light and Interactivity", "Interactive lighting experiments", "Read"),
        "ReadingNWritingElectronicTexts": ("Reading and Writing Electronic Text", "Computational writing notebooks"),
        "lightandinteractivity": ("GitHub Pages", "Site setup exercise"),
    },
    "Web projects": {
        "ScentMapping": ("Scent Mapping", "Crowdsourced scent descriptions"),
        "clean": ("Clean", "Inventory of everyday objects"),
        "invitation": ("Senior Thesis Show", "Interactive exhibition invitation", "View"),
        "weddingInivitation": ("Wedding Invitation", "CSS invitation"),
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
