"""Browse the bilingual project index with Python 3.9+ and no network access."""
import argparse
import json
from pathlib import Path
from unicodedata import normalize

ROOT = Path(__file__).resolve().parent
URL = "https://github.com/cloudwallker/"


def fold(value):
    return normalize("NFKC", value).strip().casefold()


def search(rows, terms, language=None):
    words = [fold(term) for term in terms]
    if "" in words or (language is not None and not fold(language)):
        raise ValueError("search terms and language must not be blank")
    for row in rows:
        if language and fold(row["language"]) != fold(language):
            continue
        text = "\n".join(fold(value) for value in row.values())
        if all(word in text for word in words):
            yield row


def directory(rows, zh=False):
    title = "项目目录" if zh else "Project directory"
    back = "[返回主页](README_ZH.md) · [English](PROJECTS.md)" if zh else "[Profile](README.md) · [中文](PROJECTS_ZH.md)"
    lines = ["# " + title, "", back, ""]
    group = None
    for row in rows:
        label = row["category_zh" if zh else "category"]
        if label != group:
            lines.extend(["## " + label, ""])
            group = label
        description = row["zh" if zh else "en"]
        name = row["name"]
        lines.extend([f"- **[{name}]({URL}{name}#readme)** · {row['language']} — " + description, ""])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="require every keyword in either language")
    parser.add_argument("--language", help="exact primary language, for example Python")
    parser.add_argument("--zh", action="store_true", help="display Chinese summaries")
    parser.add_argument("--json", action="store_true", help="emit full bilingual records")
    args = parser.parse_args()
    rows = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
    try:
        matches = list(search(rows, args.terms, args.language))
    except ValueError as error:
        parser.error(str(error))
    if args.json:
        print(json.dumps(matches, ensure_ascii=True, indent=2))
    else:
        for row in matches:
            print(row["name"], "·", row["zh" if args.zh else "en"])
            print(URL + row["name"])


if __name__ == "__main__":
    main()
