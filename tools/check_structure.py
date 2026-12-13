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
    '.gitignore', 'LICENSE', 'BUILD_STATUS.md', 'handbooks/README.md',
    'handbooks/Learn2Prompt.pdf', 'handbooks/03-project-brief-one-page.pdf',
    'capstone/check_handoff.py', 'capstone/duplicate-title.patch',
    'capstone/reference-b/README.md', 'capstone/reference-b/evidence.md',
    'capstone/reference-b/sensitivity.py', 'capstone/reference-b/test_sensitivity.py',
    'capstone/reference-b/sensitivity.csv', 'modules/05-git-collaboration/setup.sh',
    'modules/07-data-workflows/audit.py', 'modules/07-data-workflows/test_audit.py',
    'modules/07-data-workflows/synthetic-check.csv', 'modules/07-data-workflows/plot_notes.py',
    'README.md', 'TODO.md', 'ROADMAP.md', 'PROGRESS.md', 'SOURCES.md', 'VERIFICATION.md',
    'prompts/README.md', 'capstone/README.md', 'AGENTS.md', 'tools/review-files.txt',
    'tools/check_structure.py', 'tools/prepare_review.py', 'tools/build_handbooks.py',
)}
guide = ROOT / 'TODO.md'
for index in ('README.md', 'ROADMAP.md', 'PROGRESS.md', 'handbooks/README.md'):
    require_links(ROOT / index, [guide])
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
    pdf = ROOT / 'handbooks' / f'Learn2Prompt-{page.parent.name}.pdf'
    required.add(pdf)
    require_links(ROOT / 'handbooks' / 'README.md', [page, pdf])
    require_links(ROOT / 'README.md', [pdf])
    required.update(ROOT / 'handbooks' / 'assets' / f'{number}-{kind}.md'
                    for kind in ('reading', 'transfer', 'evidence'))
    check(len(re.findall(r'^## Worked example ', page.read_text(), re.M)) >= 2,
          f'Expected two examples for module {number}')
    answers = [ROOT / 'solutions' / task.name for task in tasks]
    require_links(guide, [page, pdf, summary, *tasks, *answers])
    require_links(page, [summary, *tasks])
    require_links(ROOT / 'README.md', [page])
    require_links(ROOT / 'ROADMAP.md', [page, *tasks])
    require_links(ROOT / 'PROGRESS.md', [page, summary, *tasks])
    for task, answer in zip(tasks, answers):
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

for template in (ROOT / 'prompts').glob('*.md'):
    if template.name == 'README.md':
        continue
    for heading in ('When to use', 'Reusable template', 'Filled-in example', 'Check the output'):
        check('## ' + heading in template.read_text(), f'{template.name} lacks {heading}')

for path in sorted(required):
    check(path.is_file(), f'Missing {path.relative_to(ROOT)}')

pages = sorted(page for page in ROOT.rglob('*.md')
               if page not in {ROOT / 'TODO.local.md', ROOT / 'PROGRESS.local.md'}
               and not any(part.startswith('.') for part in page.relative_to(ROOT).parts[:-1]))
links = 0
for page in pages:
    check('Authoring status' not in page.read_text(), f'Unfinished draft in {page}')
    for target in destinations(page):
        links += 1
        check(target.is_relative_to(ROOT) and target.is_file(),
              f'Invalid destination in {page.relative_to(ROOT)}: {target}')

if errors:
    raise SystemExit('\n'.join(errors))
print(f'PASS: {len(modules)} modules, 18 exercise IDs, 9 quiz IDs and 27 matching answer files.')
print('PASS: project, prompt library and capstone inventory.')
print(f'PASS: {links} relative file links across {len(pages)} Markdown files.')
