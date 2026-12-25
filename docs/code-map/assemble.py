"""Put data.json and notes.json into template.html and write index.html.

It checks the map first, but never writes notes: a person has to read the file
and describe it. Run from anywhere: python docs/code-map/assemble.py
"""

import html
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def find_problems(data: dict, notes: dict) -> list[str]:
    ids = {n["id"] for n in data["nodes"]}
    problems = [f"No notes for {i}" for i in sorted(ids) if not notes.get(i, {}).get("what")]
    problems += [f"Notes for {i}, which is not on the map" for i in sorted(notes.keys() - ids)]
    problems += [f"File is gone: {n['file']}" for n in data["nodes"] if not (ROOT / n["file"]).exists()]
    problems += [
        f"Line to something not on the map: {e['s']} -> {e['t']}"
        for e in data["edges"]
        if not {e["s"], e["t"]} <= ids
    ]
    mapped = {n["file"] for n in data["nodes"]}
    for pattern in ("src/**/*.py", "tests/**/*.py", "prompts/**/*.md"):
        for path in sorted(ROOT.glob(pattern)):
            name = path.relative_to(ROOT).as_posix()
            if name not in mapped:
                problems.append(f"Not on the map: {name}")
    return problems


def main() -> int:
    data = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
    notes = json.loads((HERE / "notes.json").read_text(encoding="utf-8"))
    problems = find_problems(data, notes)
    if problems:
        print("Map not written:", *problems, sep="\n  ")
        return 1
    page = (HERE / "template.html").read_text(encoding="utf-8")
    for marker, value in {
        "__TITLE__": html.escape(data["title"]),
        "__SUBTITLE__": html.escape(data["subtitle"]),
        "__DATA__": json.dumps(data, ensure_ascii=False).replace("<", "\\u003c"),
        "__NOTES__": json.dumps(notes, ensure_ascii=False).replace("<", "\\u003c"),
    }.items():
        page = page.replace(marker, value)
    (HERE / "index.html").write_text(page, encoding="utf-8")
    print(f"Wrote index.html: {len(data['nodes'])} items, {len(data['edges'])} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
