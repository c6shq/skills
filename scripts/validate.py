#!/usr/bin/env python3
"""Validate c6s plugin packaging and security boundaries."""

from __future__ import annotations

import json
import re
import shlex
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "c6s"
SKILLS = PLUGIN / "skills"
EXPECTED_SKILLS = {"setup", "find", "organize", "otp", "codes", "request", "run"}

# Commands that work the same for every account.
GLOBAL_COMMANDS = (
    ["help"], ["version"], ["doctor"], ["login"], ["profile", "list"], ["request", "config"],
)
# The owner runs this one in their own terminal.
OWNER_COMMANDS = (["c6s", "whoami"],)
# Commands that the CLI removed, or that no skill may use.
FORBIDDEN_COMMANDS = (
    ["otp", "policy"], ["item", "reveal"], ["device", "approve"], ["vault", "remove-key"],
    ["profile", "default"],
)


def documented_commands(text: str) -> list[list[str]]:
    """Read documented argv only; never execute a CLI or shell command."""
    found = []
    for block in re.findall(r"```sh\n(.*?)```", text, re.S):
        found += [line.strip() for line in block.splitlines() if line.strip().startswith("c6s ")]
    prose = re.sub(r"```.*?```", "", text, flags=re.S)
    found += [" ".join(span.split()) for span in re.findall(r"`(c6s\s+[^`]+)`", prose)]
    return [shlex.split(command) for command in found]


def explicit_profile(arguments: list[str]) -> str | None:
    """Mirror the CLI selector syntax and child-argument boundary for linting."""
    selector = None
    index = 1
    while index < len(arguments):
        argument = arguments[index]
        if argument == "--":
            break
        value = None
        if argument == "--profile":
            index += 1
            assert index < len(arguments), "Missing profile value"
            value = arguments[index].strip()
        elif argument.startswith("--profile="):
            value = argument.removeprefix("--profile=").strip()
        if value is not None:
            assert selector is None, "Duplicate profile selectors"
            assert value, "Empty profile value"
            selector = value
        index += 1
    return selector


def assert_allowed(arguments: list[str]) -> None:
    """Every command names its account, and none is removed or off limits."""
    selector = explicit_profile(arguments)
    words = arguments[3:] if arguments[1:2] == ["--profile"] else arguments[1:]
    for forbidden in FORBIDDEN_COMMANDS:
        assert words[: len(forbidden)] != forbidden, f"Not for a skill: {arguments}"
    if words[:2] == ["otp", "get"]:
        assert words[2:3] == ["REQUEST_ID"], f"Codes come from an approved session: {arguments}"
    if arguments in OWNER_COMMANDS:
        return
    if selector is None:
        if arguments[-1:] == ["--help"] and "--" not in arguments:
            return
        assert any(words[: len(name)] == name for name in GLOBAL_COMMANDS), (
            f"Unpinned example: {arguments}"
        )
        return
    assert selector == "PROFILE", f"Unpinned example: {arguments}"


def skill_documents() -> list[Path]:
    return sorted(SKILLS.rglob("*.md"))


def validate_commands() -> None:
    for path in skill_documents():
        for arguments in documented_commands(path.read_text(encoding="utf-8")):
            try:
                assert_allowed(arguments)
            except AssertionError as error:
                raise AssertionError(f"{path.relative_to(ROOT)}: {error}") from None
    for name in EXPECTED_SKILLS:
        text = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
        assert "references/profiles.md" in text, f"{name} must pin the account"


def validate_links() -> None:
    """An agent must be able to follow every packaged reference after installation."""
    for path in skill_documents():
        for href in re.findall(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
            link = urlsplit(href)
            if link.scheme or link.netloc or not link.path:
                continue
            target = (path.parent / unquote(link.path)).resolve()
            assert target.is_relative_to(PLUGIN), f"Reference escapes plugin: {path}: {href}"
            assert target.is_file(), f"Missing packaged reference: {path}: {href}"
            if link.fragment:
                headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                anchors = {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in headings}
                assert link.fragment in anchors, f"Missing heading: {path}: {href}"


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_packaging() -> None:
    codex = load_json(PLUGIN / ".codex-plugin" / "plugin.json")
    claude = load_json(PLUGIN / ".claude-plugin" / "plugin.json")
    codex_marketplace = load_json(ROOT / ".agents" / "plugins" / "marketplace.json")
    claude_marketplace = load_json(ROOT / ".claude-plugin" / "marketplace.json")

    assert codex["name"] == claude["name"] == "c6s"
    assert re.fullmatch(r"\d+\.\d+\.\d+", codex["version"])
    assert codex["version"] == claude["version"]
    assert codex["skills"] == claude["skills"] == "./skills/"
    assert codex["requires_local_executor"] is True
    assert codex["description"] == claude["description"]
    # Claude Code starts a declared server at once, so the plugin has none.
    assert not (PLUGIN / ".mcp.json").exists()
    assert "mcpServers" not in codex and "mcpServers" not in claude
    # The limits of OpenAI's directory.
    assert len(codex["interface"]["displayName"]) <= 30
    assert len(codex["interface"]["shortDescription"]) <= 30
    assert all(len(prompt) <= 128 for prompt in codex["interface"]["defaultPrompt"])
    for name in ("README.md", "LICENSE", "assets/icon.png"):
        assert (PLUGIN / name).is_file(), f"Every directory needs {name} in the plugin"
    assert codex_marketplace["name"] == claude_marketplace["name"] == "c6s-skills"
    assert codex_marketplace["plugins"][0]["source"]["path"] == "./plugins/c6s"
    assert claude_marketplace["plugins"][0]["version"] == codex["version"]
    # In particular, no skill that approves a request.
    assert {path.name for path in SKILLS.iterdir() if path.is_dir()} == EXPECTED_SKILLS
    for name in EXPECTED_SKILLS:
        skill = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
        prompt = (SKILLS / name / "agents" / "openai.yaml").read_text(encoding="utf-8")
        front = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", skill)
        assert front and front[1] == name, f"Front matter of {name}"
        assert ": " not in front[2], f"Unquoted colon in the description of {name}"
        assert "[TODO:" not in skill
        assert f"${name}" in prompt
        assert name == "codes" or "c6s:codes" not in "".join(
            path.read_text(encoding="utf-8") for path in (SKILLS / name).rglob("*.md")
        ), f"{name} must not mention codes, which OpenAI's package leaves out"


def validate_no_credentials() -> None:
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path == Path(__file__).resolve():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore").lower()
        for forbidden in ("api_key=", "access_token=", "bearer ey", "private_key=", "-----begin"):
            assert forbidden not in text, f"{path}: {forbidden}"


def main() -> None:
    validate_packaging()
    validate_commands()
    validate_links()
    validate_no_credentials()
    print("c6s skills packaging and security-boundary checks passed.")


if __name__ == "__main__":
    main()
