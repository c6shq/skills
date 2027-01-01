# c6s skills

Skills that teach Claude Code and Codex to use [c6s](https://c6svault.com), a password
manager that lets agents use a secret without seeing it. The agent asks, you approve on
your iPhone, and the approved command runs once.

c6s is in beta, and these skills are a public preview.

## Install

Install the command line tool, sign in and approve it on your iPhone:

```sh
brew install c6svault/tap/c6s-cli
c6s login
c6s device enroll
```

The skills need c6s v0.19 or newer.

Claude Code:

```sh
claude plugin marketplace add c6svault/skills
claude plugin install c6s@c6s-skills
```

Codex:

```sh
codex plugin marketplace add c6svault/skills
codex plugin add c6s@c6s-skills
```

Installing the plugin doesn't sign in, approve a device or give access to anything. It
also declares the local MCP server `c6s mcp`, which is off until you turn it on.

## Skills

| Skill | What it does |
| --- | --- |
| `c6s:setup` | Installs the CLI, connects an account and device, and finds connection problems |
| `c6s:find` | Finds items, fields and files without reading their values |
| `c6s:organize` | Creates, changes, groups, moves and shares items, and uploads files |
| `c6s:request` | Asks for approval of one exact command |
| `c6s:run` | Runs an approved command once |
| `c6s:otp` | Puts a one-time code into an approved command, or reads codes for a limited time after your approval |

The skills work with your Personal vault and with organization vaults that you can open. No
skill can approve a request: only you can, in the c6s app.

## Feedback

Report a bug or suggest something in
[feedback](https://github.com/c6svault/feedback/issues/new/choose), without secrets or
unredacted logs. Report a vulnerability privately as described in the
[security policy](https://github.com/c6svault/.github/blob/main/SECURITY.md).

## License

[MIT](LICENSE), for the skills in this repository. The c6s apps, CLI and service have their
own terms.
