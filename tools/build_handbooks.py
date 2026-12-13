"""Build the illustrated Learn2Prompt handbooks from the course Markdown."""
import argparse
import csv
from html import escape, unescape
from pathlib import Path
import re
import subprocess

import matplotlib.pyplot as plt
from weasyprint import HTML


ROOT = Path(__file__).resolve().parents[1]
BOOKS = ROOT / "handbooks"
ASSETS = BOOKS / "assets"


def series(group, count):
    return [f"{group}-{i:02}" for i in range(1, count + 1)]


MODULES = {
    "01": ("01-ai-work", ["AI-01", "AI-02", "SCI-01", "SCI-02"]),
    "02": ("02-prompt-engineering", ["AI-03", "AI-04"]),
    "03": ("03-project-brief", ["REQ-01", "DB-01"]),
    "04": ("04-coding-agent", ["AI-02", "AI-05", "AI-06", "CLI-01", "CLI-02", "TEST-01"]),
    "05": ("05-git-collaboration", series("GIT", 14) + series("GH", 4)),
    "06": ("06-debugging", series("TEST", 5) + ["DATA-02", "DATA-03"]),
    "07": ("07-data-workflows", ["AI-01"] + series("SCI", 6) + series("DATA", 6) + ["SHIP-01", "SHIP-02"]),
    "08": ("08-shipping", series("SHIP", 11)),
    "09": ("09-capstone", ["REQ-01", "AI-04", "TEST-01", "DATA-01", "SHIP-01", "CLI-02", "SCI-02"] + series("CAP", 3)),
}
PROMPTS = "README learning research planning implementation debugging review release".split()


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


def module_sections(number):
    slug, ids = MODULES[number]
    module = ROOT / "modules" / slug
    lesson = module / "README.md"
    sections = [(lesson,"lesson"), (ASSETS/f"{number}-reading.md","figure"),
                (ASSETS/f"{number}-transfer.md","transfer"), (ASSETS/f"{number}-evidence.md","evidence")]
    brief = module / "brief.md"
    if brief.is_file():
        sections.insert(1, (brief, "brief"))
    if number == "09":
        for name in ("worked", "independent", "milestones", "rubric"):
            sections.append((ROOT / "capstone" / f"{name}.md", f"capstone-{name}"))
    sections.extend((ROOT/"exercises"/f"{number}-{k}.md", f"exercise-{k}") for k in "GIQ")
    sections.append((module/"summary.md", "summary"))
    sections.extend((ROOT/"solutions"/f"{number}-{k}.md", f"solution-{k}") for k in "GIQ")
    return sections


def fragment_for(source, anchors, files, prefix):
    def destination(match):
        href = match[1]
        if href.startswith(("https://", "http://", "#")):
            return match[0]
        target = (source.parent / href).resolve()
        if not target.is_file():
            raise ValueError(f"Missing {target}")
        key = anchors.get(target) or files.setdefault(target, f"{prefix}file-{len(files) + 1}")
        return f'href="#{key}"'

    def illustration(match):
        target = (source.parent / match[1]).resolve()
        if not target.is_file():
            raise ValueError(f"Missing illustration {target}")
        return f'src="{target.as_uri()}"'

    fragment = markdown(source.read_text())
    fragment = re.sub(r'href="([^"]+)"', destination, fragment)
    fragment = re.sub(r'src="([^"]+)"', illustration, fragment)
    return re.sub(r'(<h[1-6]) id="[^"]*"', r'\1', fragment)


def render_module(number, book_links=None):
    sections = module_sections(number)
    prefix = f"m{number}-" if book_links else ""
    anchors = dict(book_links or sections)
    anchors[ROOT / "SOURCES.md"] = prefix + "references"
    paths = {}
    chunks = []
    for source, anchor in sections:
        fragment = fragment_for(source, anchors, paths, prefix)
        if anchor == "lesson":
            links = [("figure", "Illustrated notes"), ("exercise-G", "Practice"),
                     ("summary", "Field guide"), ("solution-G", "Solutions"), ("references", "Sources")]
            if number == "09":
                links.insert(1, ("capstone-worked", "Capstone"))
            nav = ' · '.join(f'<a href="#{prefix}{a}">{t}</a>' for a, t in links)
            if book_links:
                nav = '<a href="#contents">Contents</a> · ' + nav
            fragment = fragment.replace("</h1>", f'</h1><div class="jump">{nav}</div>', 1)
            fragment = f'<div class="eyebrow">Module {number}  /  Student handbook</div>' + fragment
        chunks.append(f'<section class="major {anchor} module-{number}" id="{prefix}{anchor}">{fragment}</section>')

    ids = MODULES[number][1]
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
        excerpt = unescape(body.split("**Excerpt** — ",1)[1].split("\n",1)[0])
        section = body.split("**Section** — ",1)[1].split("\n",1)[0].strip().removesuffix(chr(92))
        references.append(f'<div class="reference"><h3>{key} · {escape(name)}</h3><p>{escape(section)} · {checked}</p>'
                          f'<p>{escape(excerpt)}</p><a href="{escape(url)}">{escape(url)}</a></div>')
    appendix = f'<section class="major sources module-{number}" id="{prefix}references"><h1>References and project files</h1>'
    appendix += '<p>Each entry gives the section and access date. Open the source to check the quoted passage.</p>'
    appendix += ''.join(references) + '<h2>Files in the course download</h2>'
    for path, anchor in paths.items():
        appendix += f'<p id="{anchor}"><code>{escape(str(path.relative_to(ROOT)))}</code></p>'
    chunks.append(appendix+'</section>')
    return "".join(chunks)


def write_pdf(title, body, output):
    html = (f'<html lang="hy"><head><meta charset="utf-8"><title>{escape(title)}</title></head>'
            f'<body>{body}</body></html>')
    HTML(string=html, base_url=ROOT.as_uri()).write_pdf(output, stylesheets=[ASSETS / "print.css"])
    print(output)


def build(number):
    slug = MODULES[number][0]
    lesson = ROOT / "modules" / slug / "README.md"
    if number == "02":
        charts(lesson)
    title = lesson.read_text().splitlines()[0].removeprefix("# ")
    write_pdf(f"Learn2Prompt · {title}", render_module(number), BOOKS / f"Learn2Prompt-{slug}.pdf")
    brief = lesson.with_name("brief.md")
    if brief.is_file():
        brief_html = '<html lang="en"><meta charset="utf-8"><title>Two-person assignment tracker · Project brief</title><body><section id="brief">' + markdown(brief.read_text()) + '</section></body></html>'
        document = HTML(string=brief_html).render(stylesheets=[ASSETS/"print.css"])
        if len(document.pages) != 1:
            raise ValueError(f"{brief.name} must fit on one page")
        document.write_pdf(BOOKS / f"{slug}-one-page.pdf")


def build_course():
    anchors = {source: f"m{number}-{key}" for number in MODULES
               for source, key in module_sections(number)}
    anchors.update({ROOT / "prompts" / f"{name}.md": f"prompt-{name}" for name in PROMPTS})
    anchors[ROOT / "ROADMAP.md"] = "contents"
    anchors[ROOT / "README.md"] = "contents"
    links = []
    for number, (slug, _) in MODULES.items():
        heading = (ROOT / "modules" / slug / "README.md").read_text().splitlines()[0]
        title = escape(heading.split(" · ", 1)[-1])
        links.append(f'<a href="#m{number}-lesson"><b>{number}</b>{title}</a>')
    links.append('<a href="#prompt-README"><b>+</b>Prompt library</a>')
    front = (
        '<section id="contents"><div class="eyebrow">Complete course  /  Student edition</div>'
        '<h1>Learn2Prompt</h1>'
        '<p class="subtitle">A hands-on course in prompt engineering, AI-assisted development, and vibe coding.</p>'
        '<nav>' + "".join(links) + '</nav>'
        '<p>Սկսեք մեկ օրինակից։ Նախ գրեք ձեր կանխատեսումը, ապա ստուգեք այն գործարկմամբ։ '
        'Յուրաքանչյուր մոդուլի վերջում կան վարժություններ, ամփոփաթերթ և լուծումներ։ '
        'Հրամանները գործարկեք դասընթացի ներբեռնված պատճենում։</p>'
        '<p class="credit">Python 3.12 · Git · POSIX shell · Setup in README.md<br>'
        'Original course materials · MIT-0 · Third-party terms and credits appear with the sources.</p></section>'
    )
    chapters = [render_module(n, anchors) for n in MODULES]
    source_modules = {
        "README": "02", "learning": "03", "research": "01", "planning": "03",
        "implementation": "04", "debugging": "06", "review": "06", "release": "08",
    }
    parts = []
    for name in PROMPTS:
        files = {}
        anchors[ROOT / "SOURCES.md"] = f"m{source_modules[name]}-references"
        source = ROOT / "prompts" / f"{name}.md"
        text = fragment_for(source, anchors, files, f"prompt-{name}-")
        for path, anchor in files.items():
            text += f'<p class="credit" id="{anchor}">File in download · <code>{escape(str(path.relative_to(ROOT)))}</code></p>'
        parts.append(f'<section class="major prompt" id="prompt-{name}">'
                     '<div class="eyebrow">Prompt library</div>' + text + '</section>')
    write_pdf("Learn2Prompt · Complete course", front + "".join(chapters + parts),
              BOOKS / "Learn2Prompt.pdf")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modules", nargs="*", help="module numbers (default: all registered handbooks)")
    parser.add_argument("--course", action="store_true", help="build the integrated course from Markdown")
    args = parser.parse_args()
    selected = args.modules or ([] if args.course else MODULES)
    for item in selected:
        if item not in MODULES:
            parser.error(f"Unknown handbook: {item}")
        build(item)
    if args.course or not args.modules:
        build_course()
