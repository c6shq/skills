#!/usr/bin/env python3
"""Build the ZIP for OpenAI's plugin directory: dist/c6s-openai-VERSION.zip."""

from __future__ import annotations

import zipfile

from validate import PLUGIN, ROOT, load_json, main as validate

# OpenAI doesn't let a plugin process one-time codes, and `codes` shows them to the model.
LEFT_OUT = ("skills/codes/", ".claude-plugin/")
README_ROW = "| `codes` |"
README_CODES = (
    "- It doesn't see passwords, keys or files. With `codes`, it sees the current one-time code until\n"
    "  the time you approved is over, and never the setup key.\n"
)


def readme() -> str:
    text = (PLUGIN / "README.md").read_text(encoding="utf-8")
    assert text.count(README_CODES) == 1 and text.count(README_ROW) == 1
    text = text.replace(README_CODES, "- It doesn't see passwords, keys, files or one-time codes.\n")
    return "".join(line for line in text.splitlines(True) if not line.startswith(README_ROW))


def main() -> None:
    validate()
    version = load_json(PLUGIN / ".codex-plugin" / "plugin.json")["version"]
    target = ROOT / "dist" / f"c6s-openai-{version}.zip"
    target.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(PLUGIN.rglob("*")):
            name = path.relative_to(PLUGIN).as_posix()
            if not path.is_file() or name.startswith(LEFT_OUT):
                continue
            data = readme().encode() if name == "README.md" else path.read_bytes()
            assert b"codes`" not in data, f"{name} mentions the skill that is left out"
            archive.writestr(zipfile.ZipInfo(name), data, zipfile.ZIP_DEFLATED)
    print(target.relative_to(ROOT))


if __name__ == "__main__":
    main()
