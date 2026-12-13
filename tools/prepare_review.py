"""Build and check one module, or check all finished PDFs and optionally export a ZIP."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED

from pypdf import PdfReader

from build_handbooks import ROOT, BOOKS, MODULES, PROMPTS, build, module_sections


def check_drafts(number, module):
    lesson = module / "README.md"
    files = [lesson, module / "summary.md"]
    files.extend(BOOKS / "assets" / f"{number}-{note}.md"
                 for note in ("reading", "transfer", "evidence"))
    for kind in "GIQ":
        task = f"{number}-{kind}"
        for folder in ("exercises", "solutions"):
            page = ROOT / folder / f"{task}.md"
            if not page.read_text().startswith(f"# {task} "):
                raise ValueError(f"Incorrect assignment ID in {page}")
            files.append(page)
    for page in files:
        body = page.read_text()
        if "Authoring status" in body or not body.strip():
            raise ValueError(f"Unfinished page: {page}")
    if len(re.findall("^## Worked example ", lesson.read_text(), re.M)) < 2:
        raise ValueError("The lesson needs two worked examples")
    def items(folder):
        quiz = (ROOT / folder / f"{number}-Q.md").read_text()
        return re.findall(r"^(\d+)\. ", quiz, re.M)
    questions = items("exercises")
    if (len(questions) < 3 or questions != items("solutions")
            or questions != [str(i + 1) for i in range(len(questions))]):
        raise ValueError("Check the quiz and answer key numbering")
    print(f"Module {number}: both exercises and {len(questions)} quiz items have matching files.")


def check_handbook(number, pdf):
    reader = PdfReader(pdf)
    pages = [page.extract_text() for page in reader.pages]
    content = "\n".join(pages)
    if not re.search("[ա-ֆ]", content) or "\ufffd" in content:
        raise ValueError(f"Check Armenian text extraction in {pdf}")
    if any(content.count(f"{number}-{kind}") < 2 for kind in "GIQ"):
        raise ValueError(f"Check assignment IDs in {pdf}")
    destinations = reader.named_destinations
    for key in ("lesson", "figure", "transfer", "evidence", "exercise-G", "exercise-I", "exercise-Q",
                "summary", "solution-G", "solution-I", "solution-Q", "references"):
        if key not in destinations:
            raise ValueError(f"Missing PDF destination: {key}")
    page_number = reader.get_destination_page_number
    for page in reader.pages:
        for link in page.get("/Annots", []):
            target = link.get_object().get("/Dest")
            if isinstance(target, str) and target not in destinations:
                raise ValueError(f"Broken PDF link: {target}")
    if page_number(destinations["solution-G"]) != page_number(destinations["summary"]) + 1:
        raise ValueError("The field guide must fit one page")
    print(f"Handbook: {len(pages)} pages, navigation targets and searchable Armenian checked.")


def check_course():
    """Validate the shipped files without silently rebuilding an outdated copy."""
    for number, (slug, _) in MODULES.items():
        check_drafts(number, ROOT / "modules" / slug)
        check_handbook(number, BOOKS / f"Learn2Prompt-{slug}.pdf")
    if len(PdfReader(BOOKS / "03-project-brief-one-page.pdf").pages) != 1:
        raise ValueError("The standalone brief must fit one page")

    reader = PdfReader(BOOKS / "Learn2Prompt.pdf")
    destinations = reader.named_destinations
    position = reader.get_destination_page_number
    expected = ["contents"]
    for number in MODULES:
        prefix = f"m{number}-"
        expected.extend(prefix + key for _, key in module_sections(number))
        expected.append(prefix + "references")
    expected.extend(f"prompt-{name}" for name in PROMPTS)
    order = []
    for name in expected:
        if name not in destinations:
            raise ValueError(f"Missing course destination: {name}")
        order.append(position(destinations[name]))
    if order[0] != 0 or order != sorted(set(order)):
        raise ValueError("Check the page sequence in the course PDF")
    for number in MODULES:
        page = position(destinations[f"m{number}-summary"])
        if page + 1 != position(destinations[f"m{number}-solution-G"]):
            raise ValueError(f"Module {number} summary does not fit one page")
        lesson = position(destinations[f"m{number}-lesson"])
        if not re.search("[ա-ֆ]", reader.pages[lesson].extract_text()):
            raise ValueError(f"Check module {number} Armenian text")
    toc = set()
    for index, page in enumerate(reader.pages):
        for link in page.get("/Annots", []):
            item = link.get_object()
            target = item.get("/Dest")
            if isinstance(target, str):
                if target not in destinations:
                    raise ValueError(f"Broken link on course page {index+1}: {target}")
                if not index:
                    toc.add(target)
            elif not str(item.get("/A", {}).get("/URI", "")).startswith("https://"):
                raise ValueError(f"Unexpected PDF link on course page {index+1}")
    if toc != {f"m{n}-lesson" for n in MODULES} | {"prompt-README"}:
        raise ValueError("Unexpected targets in the table of contents")
    print(f"Complete PDF: {len(reader.pages)} pages, {len(order)} sections, contents and links checked.")


def check_structure(root):
    subprocess.run([sys.executable, "-B", str(ROOT / "tools/check_structure.py"), str(root)],
                   check=True)


def package(destination):
    if destination.suffix.lower() != ".zip":
        raise ValueError("Choose a new .zip path")
    files = (ROOT / "tools/review-files.txt").read_text().splitlines()
    if not files or len(files) != len(set(files)):
        raise ValueError("The review file list is empty or contains duplicates")
    with TemporaryDirectory() as work:
        temporary = Path(work) / "review.zip"
        with ZipFile(temporary, "w", ZIP_DEFLATED) as archive:
            for name in files:
                path = ROOT / name
                if (Path(name).is_absolute() or ".." in Path(name).parts
                        or path.resolve() != path or not path.is_file()):
                    raise ValueError(f"Invalid review file: {name}")
                archive.write(path, f"Learn2Prompt/{name}")
        with ZipFile(temporary) as archive:
            archive.extractall(work)  # Also reads and checks each member's CRC.
        extracted = Path(work) / "Learn2Prompt"
        check_structure(extracted)
        with temporary.open("rb") as source, destination.open("xb") as output:
            shutil.copyfileobj(source, output)
    print(f"Verified {len(files)} files in {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("module", choices=[*MODULES, "all"])
    parser.add_argument("--archive", type=Path, help="new ZIP path for the review copy")
    args = parser.parse_args()
    if args.module == "all":
        check_course()
    else:
        slug, _ = MODULES[args.module]
        check_drafts(args.module, ROOT / "modules" / slug)
        build(args.module)
        check_handbook(args.module, BOOKS / f"Learn2Prompt-{slug}.pdf")
    check_structure(ROOT)
    if args.archive:
        package(args.archive)
