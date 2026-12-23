"""Build the two portable downloads with Python 3.9+ and the standard library."""

from io import BytesIO
from pathlib import Path
import argparse
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "astra-craft"
SKILL = ROOT / "skills" / NAME
OUT = ROOT / "downloads"


def read(path):
    return path.read_text(encoding="utf-8").rstrip() + "\n"


def bundle():
    entry = read(SKILL / "SKILL.md")
    license_text = read(ROOT / "LICENSE")
    links = re.findall(r"\[([^\]]+)\]\((references/[-a-z]+\.md)\)", entry)
    files = {p.relative_to(SKILL).as_posix(): read(p) for p in SKILL.rglob("*")
             if p.is_file() and p.suffix in {".md", ".yaml"}}
    references = {p for p in files if p.startswith("references/")}
    if not references or references != {path for _, path in links}:
        raise ValueError("Check missing or unlinked reference files")
    if not entry.startswith(f"---\nname: {NAME}\ndescription: "):
        raise ValueError("Skill name and directory must match")
    text = entry.split("---\n", 2)[2].lstrip()
    sections = []
    for title, path in links:
        section = files[path]
        if not section.startswith(f"# {title}\n"):
            raise ValueError(f"Reference title mismatch in {path}")
        anchor = title.lower().replace(" ", "-")
        text = text.replace(f"]({path})", f"](#{anchor})")
        sections.append(section)
    portable = "\n---\n\n".join([text, *sections, "# License\n\n" + license_text])
    files["LICENSE"] = license_text
    archive = BytesIO()
    with ZipFile(archive, mode="w") as z:
        for path, content in sorted(files.items()):
            item = ZipInfo(f"{NAME}/{path}", date_time=(2026, 1, 1, 0, 0, 0))
            item.external_attr = 0o100644 << 16
            z.writestr(item, content.encode(), compress_type=ZIP_DEFLATED)
    return {f"{NAME}.md": portable.encode(), f"{NAME}.zip": archive.getvalue()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify committed downloads")
    args = parser.parse_args()
    for name, data in bundle().items():
        path = OUT / name
        if args.check:
            if not path.exists() or not equivalent(path, data):
                raise SystemExit(f"Rebuild {name} with tools/package.py")
            print(f"Verified {name}")
        else:
            OUT.mkdir(exist_ok=True)
            path.write_bytes(data)
            print(f"Built {name}")


def equivalent(path, data):
    if path.suffix != ".zip":
        return read(path).encode() == data
    with ZipFile(path) as actual, ZipFile(BytesIO(data)) as expected:
        return (sorted(actual.namelist()) == sorted(expected.namelist())
                and all(actual.read(k) == expected.read(k) for k in expected.namelist()))


if __name__ == "__main__":
    main()
