#!/usr/bin/env python3
"""Render small Quarto include fragments from maintainable YAML data files."""

from __future__ import annotations

import html
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "_generated"
PLACEHOLDER = "assets/images/team/placeholder.svg"


def load(name: str):
    """Read the small list-of-mappings YAML subset used by this website."""
    items = []
    current = None
    for raw_line in (DATA / name).read_text(encoding="utf-8").splitlines():
        line = raw_line.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue
        if line.startswith("- "):
            current = {}
            items.append(current)
            line = line[2:]
        else:
            line = line.strip()
        if current is None or ":" not in line:
            raise ValueError(f"Unsupported data syntax in {name}: {raw_line}")
        key, value = line.split(":", 1)
        value = value.strip()
        if value.startswith('"'):
            parsed = json.loads(value)
        elif value.isdigit():
            parsed = int(value)
        elif value.lower() in {"true", "false"}:
            parsed = value.lower() == "true"
        else:
            parsed = value
        current[key.strip()] = parsed
    return items


def esc(value) -> str:
    return html.escape(str(value or ""), quote=True)


def write(name: str, content: str) -> None:
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(content.rstrip() + "\n", encoding="utf-8")


def render_team() -> None:
    cards = []
    for person in sorted(load("team.yml"), key=lambda item: item.get("order", 999)):
        photo = ROOT / person.get("photo", "")
        src = person.get("photo") if photo.is_file() else PLACEHOLDER
        topic = f'<p class="topic">{esc(person.get("research_topic"))}</p>' if person.get("research_topic") else ""
        supervisors = (
            f'<p class="supervisors">Supervision: {esc(person.get("supervisors"))}</p>'
            if person.get("supervisors") else ""
        )
        cards.append(
            f'''<article class="team-card">
  <img src="{esc(src)}" alt="{esc(person['name'])}" loading="lazy">
  <h3>{esc(person['name'])}</h3>
  <div class="role">{esc(person['role'])}</div>
  {topic}
  {supervisors}
</article>'''
        )
    write("team-cards.html", '<div class="team-grid">\n' + "\n".join(cards) + "\n</div>")


def render_projects() -> None:
    cards = []
    for project in load("projects.yml"):
        cards.append(
            f'''<article class="project-card">
  <div class="meta">{esc(project['period'])} · {esc(project['reference'])}</div>
  <h3>{esc(project['title'])}</h3>
  <p><strong>{esc(project['scheme'])}</strong><br>{esc(project['role'])}</p>
  <p>{esc(project['description'])}</p>
</article>'''
        )
    write("project-cards.html", '<div class="project-grid">\n' + "\n".join(cards) + "\n</div>")


def emphasize_feixas(citation: str) -> str:
    safe = esc(citation)
    return re.sub(r"(?i)(Feixas,\s*F\.?\s*\*?)", r"<strong>\1</strong>", safe)


def render_publications() -> None:
    publications = load("publications.yml")
    chunks = ['<div class="publication-list">']
    current_year = None
    for publication in publications:
        year = str(publication.get("year", ""))
        if year != current_year:
            chunks.append(f'<h2 class="year-heading">{esc(year)}</h2>')
            current_year = year
        doi = publication.get("doi")
        doi_link = (
            f' <a class="doi" href="https://doi.org/{esc(doi)}" aria-label="Open DOI {esc(doi)}">DOI ↗</a>'
            if doi else ""
        )
        chunks.append(
            f'''<article class="publication" id="publication-{esc(publication['id'])}">
  <div class="year">{esc(year)}</div>
  <div class="citation">{emphasize_feixas(publication['citation'])}{doi_link}</div>
</article>'''
        )
    chunks.append("</div>")
    write("publications.html", "\n".join(chunks))


def render_selected() -> None:
    items = []
    for publication in load("selected-publications.yml"):
        items.append(
            f'''<article class="publication">
  <div class="year">{esc(publication['year'])}</div>
  <div class="citation"><strong>{esc(publication['title'])}</strong><br>
  {esc(publication['authors'])}. <em>{esc(publication['journal'])}</em>.
  <a class="doi" href="https://doi.org/{esc(publication['doi'])}">DOI ↗</a><br>
  <span class="meta">{esc(publication['theme'])}</span></div>
</article>'''
        )
    write("selected-publications.html", '<div class="publication-list">\n' + "\n".join(items) + "\n</div>")


if __name__ == "__main__":
    render_team()
    render_projects()
    render_publications()
    render_selected()
