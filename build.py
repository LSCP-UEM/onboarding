"""Build the LSCP onboarding website from ONBOARDING.md.

Usage: python build.py [--out _site]
Single source of truth: ONBOARDING.md. The "last updated" stamp comes from the
last git commit that touched ONBOARDING.md or the site template (UTC-03:00).
"""
import argparse
import html as html_lib
import re
import subprocess
import unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
BRT = timezone(timedelta(hours=-3))  # Brasília, no DST since 2019


def last_updated() -> datetime:
    try:
        iso = subprocess.check_output(
            ["git", "log", "-1", "--format=%cI", "--", "ONBOARDING.md", "site"],
            cwd=ROOT, text=True, stderr=subprocess.DEVNULL).strip()
        if iso:
            return datetime.fromisoformat(iso).astimezone(BRT)
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass
    return datetime.now(BRT)


def slugify(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def plain(text: str) -> str:
    return html_lib.unescape(re.sub(r"<[^>]+>", "", text)).strip()


def build(out: Path) -> None:
    md = (ROOT / "ONBOARDING.md").read_text(encoding="utf-8")
    m = re.match(r"# (.+)\n### (.+)\n", md)
    title, subtitle = m.group(1).strip(), m.group(2).strip()
    md = md[m.end():]
    md = md.replace("- [ ] ", "- %%CHECK%% ")
    body = markdown.markdown(md, extensions=["tables", "sane_lists"])
    body = re.sub(r"<hr\s*/?>", "", body)

    # Split into intro + sections at each <h2>
    parts = re.split(r"(<h2>.*?</h2>)", body)
    intro, sections, nav = parts[0], [], []
    for i in range(1, len(parts), 2):
        h2 = re.match(r"<h2>(.*?)</h2>", parts[i]).group(1)
        content = parts[i + 1]
        em = re.match(r"Etapa (\d+) — (.+)", h2)
        sid = slugify(h2)
        if em:
            num, name = em.group(1), em.group(2)
            head = (f'<h2 id="{sid}"><span class="step-num" aria-hidden="true">{num}</span>'
                    f'<span class="step-word">Etapa {num}</span> {name}</h2>')
            label = plain(re.sub(r"\s*\(.*?\)", "", name))
            nav.append((sid, num, label))
            cls = "section step"
        else:
            head = f'<h2 id="{sid}">{h2}</h2>'
            nav.append((sid, "", plain(re.sub(r"\s*\(.*?\)", "", h2))))
            cls = "section"
        # h3 anchors
        content = re.sub(r"<h3>(.*?)</h3>",
                         lambda mm: f'<h3 id="{slugify(mm.group(1))}">{mm.group(1)}</h3>', content)
        sections.append(f'<section class="{cls}" aria-labelledby="{sid}">{head}{content}</section>')
    html = intro + "".join(sections)

    # Video lists (ordered lists inside steps whose items start with a bold link)
    html = re.sub(r"<ol>(\s*<li><strong><a )", r'<ol class="videos">\1', html)
    # Prompts: blockquotes whose text is a quoted instruction -> copy button
    def prompt(mm):
        inner = mm.group(1)
        if re.match(r'\s*<p><em>"', inner):
            return ('<blockquote class="prompt">' + inner +
                    '<button type="button" class="copy" aria-label="Copiar prompt">Copiar</button>'
                    '</blockquote>')
        return '<blockquote class="note">' + inner + '</blockquote>'
    html = re.sub(r"<blockquote>(.*?)</blockquote>", prompt, html, flags=re.S)
    # Tables scroll on small screens
    html = html.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    # Checklist
    counter = iter(range(1000))
    html = re.sub(r"<ul>(\s*<li>%%CHECK%%)", r'<ul class="checklist">\1', html)
    html = re.sub(r"<li>%%CHECK%% (.*?)</li>",
                  lambda mm: (lambda k: f'<li><label><input type="checkbox" data-k="c{k}">'
                                        f'<span>{mm.group(1)}</span></label></li>')(next(counter)),
                  html, flags=re.S)
    # External links open in a new tab
    html = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', html)

    nav_html = "".join(
        f'<li><a href="#{sid}" data-target="{sid}"><span class="node">{num}</span>'
        f'<span class="nav-label">{html_lib.escape(label)}</span></a></li>'
        for sid, num, label in nav)

    upd = last_updated()
    stamp = upd.strftime("%d/%m/%Y às %H:%M")
    head_title, _, head_org = title.partition(" — ")
    template = (ROOT / "site" / "template.html").read_text(encoding="utf-8")
    page = (template.replace("{{TITLE}}", html_lib.escape(title))
            .replace("{{H1}}", html_lib.escape(head_title))
            .replace("{{ORG}}", html_lib.escape(head_org))
            .replace("{{SUBTITLE}}", html_lib.escape(subtitle))
            .replace("{{STAMP}}", stamp)
            .replace("{{STAMP_ISO}}", upd.isoformat())
            .replace("{{NAV}}", nav_html)
            .replace("{{CONTENT}}", html))
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    for f in ("style.css", "app.js"):
        (out / f).write_text((ROOT / "site" / f).read_text(encoding="utf-8"), encoding="utf-8")
    (out / ".nojekyll").write_text("")
    print(f"built {out / 'index.html'} (last updated {stamp})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="_site")
    build(ROOT / ap.parse_args().out)
