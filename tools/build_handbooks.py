"""Build the illustrated Learn2Prompt handbooks from the course Markdown."""
import argparse
import csv
from html import escape
from pathlib import Path
import re
import subprocess

import matplotlib.pyplot as plt
from weasyprint import HTML


ROOT = Path(__file__).resolve().parents[1]
BOOKS = ROOT / "handbooks"
ASSETS = BOOKS / "assets"
MODULES = {
    "01": ("01-ai-work", ["AI-01", "AI-02", "SCI-01", "SCI-02"]),
    "02": ("02-prompt-engineering", ["AI-03", "AI-04"]),
    "03": ("03-project-brief", ["REQ-01", "DB-01"]),
    "04": ("04-coding-agent", ["AI-02", "AI-05", "AI-06", "CLI-01", "CLI-02", "TEST-01"]),
}


def charts(lesson):
    text = lesson.read_text()
    cases = re.findall(r"^\| ([A-D]) \| `[^`]+` \| ([01]) \| `[^`]+` \| ([01]) \|$", text, re.M)
    if len(cases) != 4:
        raise ValueError("Expected four scored cases in the Module 02 lesson")
    plt.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "Learn2Prompt", "font.size": 10})
    fig, ax = plt.subplots(figsize=(7.0, 1.8), layout="constrained")
    for x, (case, v1, v2) in enumerate(cases):
        for y, result in enumerate([v1,v2]):
            passed = result == "1"
            ax.add_patch(plt.Rectangle((x-.47, y-.42), .94, .84,
                                       color="#d5eee7" if passed else "#f8e0d4"))
            ax.text(x, y, "✓  Pass" if passed else "×  Fail", ha="center", va="center",
                    color="#124d43" if passed else "#813617", weight="bold")
    ax.set(xlim=(-.5, 3.5), ylim=(1.5, -.5), yticks=[0,1], yticklabels=["V1","V2"],
           xticks=range(4), xticklabels=["A · Ani","B · Aram","C · My tasks","D · Our tasks"])
    ax.xaxis.tick_top()
    ax.tick_params(length=0,pad=5)
    ax.spines[:].set_visible(False)
    fig.savefig(ASSETS / "scores.svg", metadata={"Date": None})
    plt.close(fig)

    with (ROOT/"projects/materials-analysis/report/comparison.csv").open() as stream:
        rows = [r for r in csv.DictReader(stream) if r["after_MPa"]]
    pos = [float(r["position_mm"]) for r in rows]
    after = [float(r["after_MPa"]) for r in rows]
    decrease = [float(r["before_MPa"]) - a for r,a in zip(rows,after)]
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.8), layout="constrained")
    for ax, values, winner, title in zip(axes, [after, decrease], [min(after), max(decrease)],
                                     ["Lowest final stress", "Largest decrease"]):
        bars = ax.barh(range(len(pos)), values, height=.58,
                       color=["#1b7161" if v == winner else "#98acb8" for v in values])
        ax.bar_label(bars, fmt="%g", padding=3)
        ax.set_yticks(range(len(pos)), [f"{x:g} mm" for x in pos])
        ax.invert_yaxis()
        ax.axvline(0, color="#516675", linewidth=.7)
        ax.set_xlabel("MPa")
        ax.set_title(title, loc="left", fontweight="bold")
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0)
        ax.margins(x=.22)
    fig.savefig(ASSETS / "rank.svg", metadata={"Date": None})
    plt.close(fig)


def markdown(text):
    return subprocess.run(["pandoc","-f","gfm","-t","html5","--wrap=none","--no-highlight"],
                          input=text, text=True, capture_output=True, check=True).stdout


def build(number):
    slug, ids = MODULES[number]
    module = ROOT / "modules" / slug
    lesson = module / "README.md"
    if number == "02":
        charts(lesson)
    sections = [(lesson,"lesson"), (ASSETS/f"{number}-reading.md","figure"),
                (ASSETS/f"{number}-transfer.md","transfer"), (ASSETS/f"{number}-evidence.md","evidence")]
    brief = module / "brief.md"
    if brief.is_file():
        sections.insert(1, (brief, "brief"))
    sections.extend((ROOT/"exercises"/f"{number}-{k}.md", f"exercise-{k}") for k in "GIQ")
    sections.append((module/"summary.md", "summary"))
    sections.extend((ROOT/"solutions"/f"{number}-{k}.md", f"solution-{k}") for k in "GIQ")
    anchors = dict(sections)
    anchors[ROOT/"SOURCES.md"] = "references"
    paths = {}
    def destination(match, source):
        href = match[1]
        if href.startswith(("https://","http://","#")):
            return match[0]
        target = (source.parent / href).resolve()
        if not target.is_file():
            raise ValueError(f"Missing {target}")
        key = anchors.get(target)
        if not key:
            key = paths.setdefault(target, f"file-{len(paths)+1}")
        return f'href="#{key}"'

    title = lesson.read_text().splitlines()[0].removeprefix("# ")
    chunks = []
    for source, anchor in sections:
        fragment = markdown(source.read_text())
        fragment = re.sub(r'href="([^"]+)"',lambda m: destination(m,source),fragment)
        fragment = re.sub(r'src="([^"]+)"',lambda m: f'src="{(source.parent/m[1]).resolve().as_uri()}"',fragment)
        # Section anchors are globally unique. Pandoc's per-file heading IDs can repeat.
        fragment = re.sub(r'(<h[1-6]) id="[^"]*"',r'\1',fragment)
        if anchor == "lesson":
            nav = ' · '.join(f'<a href="#{a}">{t}</a>' for a,t in [
                ("figure","Illustrated notes"),("exercise-G","Practice"),("summary","Field guide"),
                ("solution-G","Solutions"),("references","Sources")])
            fragment = fragment.replace("</h1>", f'</h1><div class="jump">{nav}</div>', 1)
            fragment = f'<div class="eyebrow">Module {number}  /  Student handbook</div>' + fragment
        chunks.append(f'<section class="major" id="{anchor}">{fragment}</section>')

    register = (ROOT/"SOURCES.md").read_text()
    default_date = re.search(r"^\*\*Access date unless specified\*\* — ([0-9-]+)", register, re.M)[1]
    references = []
    for key in ids:
        entry = re.search(rf"^### {key} · (.+?)\n(.*?)(?=^#|\Z)",register,re.M|re.S)
        if not entry:
            raise ValueError(f"Missing source {key}")
        name, body = entry.groups()
        date = re.search(r"\*\*Access date\*\* — (\d{4}-\d{2}-\d{2})", body)
        checked = date[1] if date else default_date
        url = re.search(r'\[Open source\]\((.*?)\)',body)[1]
        excerpt = body.split("**Excerpt** — ",1)[1].split("\n",1)[0]
        section = body.split("**Section** — ",1)[1].split("\n",1)[0].strip()
        references.append(f'<div class="reference"><h3>{key} · {escape(name)}</h3><p>{escape(section)} · {checked}</p>'
                          f'<p>{escape(excerpt)}</p><a href="{escape(url)}">{escape(url)}</a></div>')
    appendix = '<section class="major sources" id="references"><h1>References and project files</h1>'
    appendix += '<p>Each entry gives the section and access date. Open the source to check the quoted passage.</p>'
    appendix += ''.join(references) + '<h2>Files in the course download</h2>'
    for path, anchor in paths.items():
        appendix += f'<p id="{anchor}"><code>{escape(str(path.relative_to(ROOT)))}</code></p>'
    chunks.append(appendix+'</section>')
    html = f'<html lang="hy"><head><meta charset="utf-8"><title>Learn2Prompt · {escape(title)}</title></head><body>' + ''.join(chunks)+'</body></html>'
    output = BOOKS / f"Learn2Prompt-{slug}.pdf"
    HTML(string=html, base_url=ROOT.as_uri()).write_pdf(output,stylesheets=[ASSETS/"print.css"])
    print(output)
    if brief.is_file():
        brief_html = '<html lang="en"><meta charset="utf-8"><title>Two-person assignment tracker · Project brief</title><body><section id="brief">' + markdown(brief.read_text()) + '</section></body></html>'
        document = HTML(string=brief_html).render(stylesheets=[ASSETS/"print.css"])
        if len(document.pages) != 1:
            raise ValueError(f"{brief.name} must fit on one page")
        document.write_pdf(BOOKS / f"{slug}-one-page.pdf")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modules", nargs="*", help="module numbers (default: all registered handbooks)")
    for item in parser.parse_args().modules or MODULES:
        if item not in MODULES:
            parser.error(f"Unknown handbook: {item}")
        build(item)
