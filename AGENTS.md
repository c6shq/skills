# Agent guidance

- Treat every plugin command as constrained by the invoking user's authorization.
- Never add a skill or MCP tool that approves its own c6s request.
- Never include credentials, vault values, private keys, tokens, account exports, or
  protected configuration in this repository.
- Keep Codex and Claude plugin versions aligned. Grok Build reads the Claude manifest.
- The plugin has no MCP server: Claude Code starts a declared one at once, whatever
  `enabled` says.
- OpenAI's directory takes no plugin that handles one-time codes or passwords itself, so
  `scripts/package_openai.py` leaves out `codes`. No other skill may mention it.
- Commit messages must use `{type}: {imperative message}`.
