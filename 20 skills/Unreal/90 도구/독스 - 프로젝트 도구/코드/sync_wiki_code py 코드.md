---
분류: 도구
성격: 독스
tags:
  - devunreal
  - 도구
---

# sync_wiki_code py 코드

상위: [독스 - 프로젝트 도구](독스%20-%20프로젝트%20도구.md)

`90 도구/sync_wiki_code.py`

<!-- code: 90 도구/sync_wiki_code.py -->
<details>
<summary>sync_wiki_code.py (177줄)</summary>

```python
# -*- coding: utf-8 -*-
"""Fills the code toggles in the Dev_Unreal notes with the current source.

A note marks a slot like this:

    <!-- code: Source/RollBall/Skill/RollBallSkillGraph.h -->
    <!-- /code -->

Everything between the two markers is replaced with a details block holding
the file as it is right now. Run this after changing the source, so the wiki
never drifts away from the code.
"""

import io
import os
import re
import sys

# Code can live in the game project or beside the notes. The tools sit
# here so the game project holds nothing but the game.
def _project_root():
    # PC 마다 다른 경로는 볼트의 "RollBall 경로.md" 한 곳에서 읽는다.
    note = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "10 프로젝트", "RollBall", "RollBall 경로.md")
    m = re.search(r"^코드 프로젝트 경로:[ \t]*(\S.*?)[ \t]*$", io.open(note, encoding="utf-8-sig").read(), re.M)
    if not m:
        raise SystemExit("경로가 비어 있다: " + os.path.normpath(note))
    return m.group(1).strip("`\"")


NOTES_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE_ROOTS = [_project_root(), NOTES_ROOT]

LANGUAGE_BY_SUFFIX = {
    ".h": "cpp",
    ".cpp": "cpp",
    ".cs": "csharp",
    ".py": "python",
    ".csv": "csv",
    ".md": "markdown",
    ".ini": "ini",
}

OPEN = re.compile(r"<!-- code: ([^()<>]+?) -->")
CLOSE = "<!-- /code -->"


def block_for(relative_path):
    full = None
    for root in SOURCE_ROOTS:
        candidate = os.path.join(root, relative_path.replace("/", os.sep))
        if os.path.isfile(candidate):
            full = candidate
            break

    if full is None:
        return None, "파일 없음: " + relative_path

    text = io.open(full, encoding="utf-8-sig").read().rstrip("\n")
    language = LANGUAGE_BY_SUFFIX.get(os.path.splitext(full)[1], "")
    name = os.path.basename(full)
    lines = text.count("\n") + 1

    body = [
        "<details>",
        "<summary>%s (%d줄)</summary>" % (name, lines),
        "",
        "```" + language,
        text,
        "```",
        "",
        "</details>",
    ]
    return "\n".join(body), None


def fenced_ranges(text):
    """Character ranges inside ``` fences.

    A note that explains the marker shows it as an example inside a fence.
    Filling that one would paste a whole file into the explanation.
    """
    ranges = []
    open_at = None
    position = 0

    for line in text.splitlines(True):
        if line.lstrip().startswith("```"):
            if open_at is None:
                open_at = position
            else:
                ranges.append((open_at, position + len(line)))
                open_at = None
        position += len(line)

    if open_at is not None:
        ranges.append((open_at, len(text)))

    return ranges


def sync(note_path):
    original = io.open(note_path, encoding="utf-8").read()
    skip = fenced_ranges(original)
    out = []
    index = 0
    filled = 0
    problems = []

    while True:
        match = OPEN.search(original, index)
        if match is None:
            out.append(original[index:])
            break

        if any(start <= match.start() < end for start, end in skip):
            out.append(original[index:match.end()])
            index = match.end()
            continue

        # 줄 맨 앞의 닫는 표시만 본다. 이 파일을 싣는 노트는 코드 안에도 같은 글자가 있다.
        close_at = original.find("\n" + CLOSE, match.end())
        if close_at == -1:
            problems.append("닫는 표시가 없다: " + match.group(1))
            out.append(original[index:])
            break

        block, error = block_for(match.group(1))
        if error is not None:
            problems.append(error)
            out.append(original[index:close_at])
            index = close_at
            continue

        out.append(original[index:match.end()])
        out.append("\n" + block)
        index = close_at
        filled += 1

    result = "".join(out)
    if result != original:
        io.open(note_path, "w", encoding="utf-8", newline="\n").write(result)

    return filled, problems


def main():
    if not os.path.isdir(NOTES_ROOT):
        print("노트 폴더가 없다: " + NOTES_ROOT)
        return 1

    total = 0
    all_problems = []

    for folder, _, files in os.walk(NOTES_ROOT):
        if ".obsidian" in folder:
            continue
        for name in sorted(files):
            if not name.endswith(".md"):
                continue
            path = os.path.join(folder, name)
            filled, problems = sync(path)
            if filled or problems:
                print("%-44s 코드 %d개" % (name, filled))
            total += filled
            all_problems.extend(problems)

    print("")
    print("채운 코드 블록 %d개" % total)

    for problem in all_problems:
        print("  문제: " + problem)

    return 1 if all_problems else 0


if __name__ == "__main__":
    sys.exit(main())
```

</details>
<!-- /code -->
