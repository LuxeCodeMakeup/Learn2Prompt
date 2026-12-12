"""Check the Learn2Prompt file inventory and its relative Markdown file links."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
errors = []


def check(condition, description):
    if not condition:
        errors.append(description)


def destinations(page):
    for href in re.findall(r'\[[^\]\n]*\]\(([^)\n]+)\)', page.read_text()):
        target = urlsplit(href)
        if target.scheme or target.netloc or not target.path:
            continue
        yield (page.parent / unquote(target.path)).resolve()


def require_links(page, files):
    if page.is_file():
        targets = set(destinations(page))
        for file in files:
            check(file in targets, f'{page.relative_to(ROOT)} must link to {file.relative_to(ROOT)}')


required = {ROOT / name for name in (
    '.gitignore', 'LICENSE',
    'README.md', 'ROADMAP.md', 'PROGRESS.md', 'SOURCES.md', 'VERIFICATION.md',
    'prompts/README.md', 'capstone/README.md', 'AGENTS.md', 'tools/review-files.txt',
    'tools/check_structure.py', 'tools/prepare_review.py', 'tools/build_handbooks.py',
)}
module_dir = ROOT / 'modules'
modules = sorted(module_dir.glob('*/README.md'))
check([page.parent.name[:3] for page in modules] == [f'{i:02}-' for i in range(1, 10)],
      'Expected nine module folders numbered 01 through 09')
exercise_ids = {f'{i:02}-{kind}' for i in range(1, 10) for kind in ('G', 'I', 'Q')}
for folder in ('exercises', 'solutions'):
    actual = {file.stem for file in (ROOT / folder).glob('*.md')}
    check(actual == exercise_ids, f'{folder} IDs differ: {sorted(actual ^ exercise_ids)}')

for page in modules:
    number = page.parent.name[:2]
    summary = page.with_name('summary.md')
    tasks = [ROOT / 'exercises' / f'{number}-{kind}.md' for kind in ('G', 'I', 'Q')]
    required.add(summary)
    require_links(page, [summary, *tasks])
    require_links(ROOT / 'README.md', [page])
    require_links(ROOT / 'ROADMAP.md', [page, *tasks])
    require_links(ROOT / 'PROGRESS.md', [page, summary, *tasks])
    for task in tasks:
        answer = ROOT / 'solutions' / task.name
        require_links(task, [page, answer])
        require_links(answer, [task])

for project, app, data in (
    ('assignment-tracker', 'tracker', 'sample_tasks.csv'),
    ('materials-analysis', 'analysis', 'synthetic_stress.csv'),
):
    folder = ROOT / 'projects' / project
    required.update(folder / item for item in ('README.md', 'prompt-trace.md', 'data/README.md'))
    required.add(folder / 'data' / data)
    for variant in ('starter', 'solution'):
        required.update(folder / variant / name for name in
                        ('README.md', f'{app}.py', f'tests/test_{app}.py'))

for folder, names in (
    ('prompts', 'learning research planning implementation debugging review release'),
    ('capstone', 'worked independent milestones rubric'),
):
    pages = [ROOT / folder / f'{name}.md' for name in names.split()]
    required.update(pages)
    require_links(ROOT / folder / 'README.md', pages)

for path in sorted(required):
    check(path.is_file(), f'Missing {path.relative_to(ROOT)}')

pages = sorted(page for page in ROOT.rglob('*.md')
               if not any(part.startswith('.') for part in page.relative_to(ROOT).parts[:-1]))
links = 0
for page in pages:
    for target in destinations(page):
        links += 1
        check(target.is_relative_to(ROOT) and target.is_file(),
              f'Invalid destination in {page.relative_to(ROOT)}: {target}')

if errors:
    raise SystemExit('\n'.join(errors))
print(f'PASS: {len(modules)} modules, 18 exercise IDs, 9 quiz IDs and 27 matching answer files.')
print('PASS: project, prompt library and capstone inventory.')
print(f'PASS: {links} relative file links across {len(pages)} Markdown files.')
