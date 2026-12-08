#!/usr/bin/env python3
"""Generate the static course/unit index served by GitHub Pages."""

import argparse
import json
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
COURSES_DIR = ROOT / "courses"
INDEX_PATH = COURSES_DIR / "course-index.json"
COURSE_ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
UNIT_ID_PATTERN = re.compile(r"^Unit_(\d+)$", re.IGNORECASE)


def natural_unit_key(unit_id):
    match = UNIT_ID_PATTERN.fullmatch(unit_id)
    return int(match.group(1)), unit_id


def find_revision():
    try:
        return subprocess.check_output(
            ["git", "log", "-1", "--format=%H", "--", "courses"],
            cwd=ROOT,
            text=True,
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def generate_course_index(revision):
    courses = []
    for course_dir in sorted(COURSES_DIR.iterdir(), key=lambda path: path.name.casefold()):
        if (not course_dir.is_dir() or not COURSE_ID_PATTERN.fullmatch(course_dir.name)
                or not (course_dir / "course_details.json").is_file()):
            continue
        units_dir = course_dir / "Units"
        if not units_dir.is_dir():
            continue
        units = sorted(
            (
                unit_dir.name
                for unit_dir in units_dir.iterdir()
                if unit_dir.is_dir() and UNIT_ID_PATTERN.fullmatch(unit_dir.name)
            ),
            key=natural_unit_key,
        )
        courses.append({"id": course_dir.name, "units": units})

    return {
        "schemaVersion": 1,
        "revision": revision or "working-tree",
        "courses": courses,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", default=find_revision())
    args = parser.parse_args()
    INDEX_PATH.write_text(
        json.dumps(generate_course_index(args.revision), indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {INDEX_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
