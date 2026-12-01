#!/usr/bin/env python3
"""Check that export-notebooks.py and sync-pages-export.py refuse a start-page notebook. Writes only into scratch folders, no network, takes seconds.

Both tools clear the folder of a notebook before they write into it. For a start-page notebook that folder holds a whole course, with every lesson below it.
The check runs each tool on made-up pages folders: for each refused path the tool must stop with exit status 2 and leave every file as it was.
It also checks that a lesson is still synced, and that the rule refuses exactly those notebooks of the repository that have another notebook below their folder.

Exit status 0: the guard works; 1: a check fails.
"""
import importlib.util
import pathlib
import subprocess
import sys
import tempfile

from gen_hub import start_page_error

TOOLS = pathlib.Path(__file__).resolve().parent
REPO_ROOT = TOOLS.parent
LESSON = "modern_greek/ellinika_b/chapter_01/chapter_01_notebook.py"
REFUSED = (      # (notebook path, the folder the tool would clear)
    ("notebook.py", "."),
    ("modern_greek/notebook.py", "modern_greek"),
    ("ancient_greek/palaestra/notebook.py", "ancient_greek/palaestra"),  # no start page of its own, but one lies below it
    ("modern_greek/ellinika_b/../notebook.py", "modern_greek"),
)

_spec = importlib.util.spec_from_file_location("check_embedded_data", TOOLS / "check-embedded-data.py")
_embedded = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_embedded)       # the list of exported notebooks is defined there once


def run(tool: str, *args: str) -> "subprocess.CompletedProcess[str]":
    return subprocess.run([sys.executable, str(TOOLS / tool), *args], cwd=REPO_ROOT, capture_output=True, text=True, timeout=600)


def made_up_pages(root: pathlib.Path, folder: str) -> None:
    (root / folder / "lesson").mkdir(parents=True)
    (root / folder / "lesson" / "index.html").write_text(root.name, encoding="utf-8")


def contents(root: pathlib.Path) -> "dict[str, bytes]":
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}


def check_tools(tmp: pathlib.Path) -> "list[str]":
    failures = []
    for number, (notebook, folder) in enumerate(REFUSED):
        base = tmp / str(number)
        source, other = base / "source", base / "other"
        made_up_pages(source, folder)
        made_up_pages(other, folder)
        before = contents(base)
        for tool, args in (("export-notebooks.py", ["--pages-dir", str(source), "--no-embed", "--no-pack", notebook]),
                           ("sync-pages-export.py", ["--source-dir", str(source), "--github-dir", str(other), notebook])):
            done = run(tool, *args)
            if done.returncode != 2 or contents(base) != before:
                failures.append(f"{tool} did not refuse {notebook}: exit status {done.returncode}, files changed: {contents(base) != before}")
    source, other = tmp / "lesson" / "source", tmp / "lesson" / "other"
    made_up_pages(source, str(pathlib.Path(LESSON).parent))
    done = run("sync-pages-export.py", "--source-dir", str(source), "--github-dir", str(other), LESSON)
    if done.returncode or contents(other) != contents(source):
        failures.append(f"sync-pages-export.py did not sync the lesson {LESSON}: exit status {done.returncode} {done.stderr.strip()[-300:]}")
    return failures


def check_notebooks() -> "list[str]":
    notebooks = [p.relative_to(REPO_ROOT) for p in _embedded.lesson_notebooks(pathlib.Path("."))]
    above = {n for n in notebooks if any(n.parent in other.parent.parents for other in notebooks)}
    refused = {n for n in notebooks if start_page_error(n)}
    print(f"{len(notebooks)} notebooks: {len(refused)} refused, {len(above)} have a notebook below their folder")
    return [f"{n}: refused {n in refused}, has a notebook below {n in above}" for n in sorted(above ^ refused)]


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        failures = check_tools(pathlib.Path(tmp)) + check_notebooks()
    for failure in failures:
        print(f"FAIL {failure}")
    print("export guard: ok" if not failures else f"export guard: {len(failures)} check(s) failed")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
