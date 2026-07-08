"""
Writes HANSTER on your GitHub contribution graph using backdated commits.
Run once inside this repo, then: git push
"""

import subprocess
import os
from datetime import datetime, timedelta, timezone

FONT = {
    'H': [
        [1, 0, 0, 1],
        [1, 0, 0, 1],
        [1, 1, 1, 1],
        [1, 0, 0, 1],
        [1, 0, 0, 1],
    ],
    'A': [
        [0, 1, 1, 0],
        [1, 0, 0, 1],
        [1, 1, 1, 1],
        [1, 0, 0, 1],
        [1, 0, 0, 1],
    ],
    'N': [
        [1, 0, 0, 1],
        [1, 1, 0, 1],
        [1, 0, 1, 1],
        [1, 0, 0, 1],
        [1, 0, 0, 1],
    ],
    'S': [
        [0, 1, 1, 1],
        [1, 0, 0, 0],
        [0, 1, 1, 0],
        [0, 0, 0, 1],
        [1, 1, 1, 0],
    ],
    'T': [
        [1, 1, 1],
        [0, 1, 0],
        [0, 1, 0],
        [0, 1, 0],
        [0, 1, 0],
    ],
    'E': [
        [1, 1, 1, 1],
        [1, 0, 0, 0],
        [1, 1, 1, 0],
        [1, 0, 0, 0],
        [1, 1, 1, 1],
    ],
    'R': [
        [1, 1, 1, 0],
        [1, 0, 0, 1],
        [1, 1, 1, 0],
        [1, 0, 1, 0],
        [1, 0, 0, 1],
    ],
}

TEXT = "HANSTER"
COMMITS_PER_CELL = 4  # more commits = darker cell
ROW_OFFSET = 1        # row 0 = Sunday; offset 1 centers letters vertically
COL_OFFSET = 2        # leave a small left margin


def build_cells(text):
    cells = []
    col = COL_OFFSET
    for char in text:
        letter = FONT[char]
        for r, row_data in enumerate(letter):
            for c, val in enumerate(row_data):
                if val:
                    cells.append((ROW_OFFSET + r, col + c))
        col += len(letter[0]) + 1
    return cells


def graph_start():
    today = datetime.now(timezone.utc).date()
    days_since_sunday = (today.weekday() + 1) % 7
    this_sunday = today - timedelta(days=days_since_sunday)
    return this_sunday - timedelta(weeks=52)


def stamp(date, message):
    date_str = date.strftime("%Y-%m-%dT12:00:00")
    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = date_str
    env["GIT_COMMITTER_DATE"] = date_str
    with open("activity.log", "a", encoding="utf-8") as f:
        f.write(f"{date_str}\n")
    subprocess.run(["git", "add", "activity.log"], check=True)
    subprocess.run(["git", "commit", "-m", message], check=True, env=env)


def main():
    start = graph_start()
    cells = build_cells(TEXT)
    total = len(cells) * COMMITS_PER_CELL

    print(f"Graph start : {start}")
    print(f"Active cells: {len(cells)}")
    print(f"Commits     : {total}")
    print()

    for i, (row, col) in enumerate(sorted(cells)):
        date = start + timedelta(weeks=col, days=row)
        for j in range(COMMITS_PER_CELL):
            stamp(date, f"art ({row},{col}) {j+1}/{COMMITS_PER_CELL}")
        print(f"  [{i+1}/{len(cells)}] cell ({row},{col}) → {date}")

    print("\nDone! Run:  git push")


if __name__ == "__main__":
    main()
