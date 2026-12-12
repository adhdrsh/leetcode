"""Start a new LeetCode problem and keep the README's progress table up to date.

    python3 lc.py 49 group-anagrams medium "Arrays & Hashing"
    python3 lc.py --readme

The first form makes a folder like 0049-group-anagrams/ with a solution.py and a
notes.md to fill in, then rebuilds the README table. The second only rebuilds
the table, for when you've edited a notes.md by hand.
"""

import argparse
import datetime
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
README = ROOT / "README.md"
START = "<!-- table:start -->"
END = "<!-- table:end -->"
DIFFICULTIES = ("easy", "medium", "hard")
FOLDER = re.compile(r"^(\d{4})-([a-z0-9-]+)$")


def title_from_slug(slug):
    small = {"a", "an", "and", "of", "in", "on", "the", "to", "ii", "iii", "iv"}
    words = slug.split("-")
    out = []
    for i, w in enumerate(words):
        if w in ("ii", "iii", "iv"):
            out.append(w.upper())
        elif i and w in small:
            out.append(w)
        else:
            out.append(w.capitalize())
    return " ".join(out)


def new_problem(number, slug, difficulty, pattern):
    slug = slug.strip().lower()
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        sys.exit("The slug is the part of the URL after /problems/, e.g. group-anagrams")
    folder = ROOT / f"{number:04d}-{slug}"
    if folder.exists():
        sys.exit(f"{folder.name} already exists")
    title = title_from_slug(slug)
    link = f"https://leetcode.com/problems/{slug}/"
    folder.mkdir()
    (folder / "solution.py").write_text(
        f'"""{number}. {title}: {link}"""\n'
        "from typing import List, Optional\n\n\n"
        "class Solution:\n"
        "    pass\n"
    )
    (folder / "notes.md").write_text(
        f"# {number}. {title}\n\n"
        f"- Link: {link}\n"
        f"- Difficulty: {difficulty.capitalize()}\n"
        f"- Pattern: {pattern}\n"
        f"- Solved: {datetime.date.today().isoformat()}\n\n"
        "## Idea\n\n\n"
        "## Complexity\n\n"
        "- Time: O()\n"
        "- Space: O()\n\n"
        "## What tripped me up\n\n"
    )
    print(f"Made {folder.name}/ with solution.py and notes.md")
    return folder, title


def read_notes(folder):
    fields = {}
    notes = folder / "notes.md"
    if notes.exists():
        for line in notes.read_text().splitlines():
            m = re.match(r"^- (Link|Difficulty|Pattern|Solved): (.*)$", line)
            if m:
                fields[m.group(1)] = m.group(2).strip()
    return fields


def rebuild_readme():
    rows = []
    for folder in sorted(p for p in ROOT.iterdir() if p.is_dir() and FOLDER.match(p.name)):
        number, slug = FOLDER.match(folder.name).groups()
        f = read_notes(folder)
        rows.append(
            f"| {int(number)} | [{title_from_slug(slug)}]({f.get('Link', '')}) "
            f"| {f.get('Difficulty', '')} | {f.get('Pattern', '')} "
            f"| [solution]({folder.name}/solution.py) · [notes]({folder.name}/notes.md) |"
        )
    counts = {d: 0 for d in DIFFICULTIES}
    for folder in ROOT.iterdir():
        if folder.is_dir() and FOLDER.match(folder.name):
            d = read_notes(folder).get("Difficulty", "").lower()
            if d in counts:
                counts[d] += 1
    summary = (
        f"**{len(rows)} solved**: {counts['easy']} easy, "
        f"{counts['medium']} medium, {counts['hard']} hard\n\n"
    )
    table = (
        "| # | Problem | Difficulty | Pattern | Files |\n"
        "|---|---|---|---|---|\n" + "\n".join(rows)
    )
    text = README.read_text()
    before, rest = text.split(START, 1)
    _, after = rest.split(END, 1)
    README.write_text(f"{before}{START}\n{summary}{table}\n{END}{after}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("number", nargs="?", type=int, help="problem number, e.g. 49")
    ap.add_argument("slug", nargs="?", help="from the URL, e.g. group-anagrams")
    ap.add_argument("difficulty", nargs="?", choices=DIFFICULTIES)
    ap.add_argument("pattern", nargs="?", help='e.g. "Two Pointers"')
    ap.add_argument("--readme", action="store_true", help="only rebuild the README table")
    args = ap.parse_args()

    if args.readme:
        rebuild_readme()
        print("README table rebuilt")
        return
    if not (args.number and args.slug and args.difficulty and args.pattern):
        ap.error("give the number, slug, difficulty and pattern, or --readme")

    folder, title = new_problem(args.number, args.slug, args.difficulty, args.pattern)
    rebuild_readme()
    print("README table updated. When you've solved it and written the notes:\n")
    print(f'  git add -A && git commit -m "Solve {args.number} {title} ({args.pattern})" && git push')


if __name__ == "__main__":
    main()
