# c6s Skills

Official public-preview skills and plugins for [c6s](https://c6s.app),
the approval-gated secret system displayed to users as Cerberus.

These workflow definitions help agents use the c6s CLI through explicit access
boundaries. Approval-bound actions conceal values; a separately owner-permitted OTP
read returns only the current code and expiry for its authorized destination.
Product source code remains private during beta.

The single `c6s` plugin provides six intentionally separated workflows:

- `c6s:setup` — install, connect, configure, and diagnose c6s;
- `c6s:find` — locate and inspect organization coordination and vault metadata without values;
- `c6s:otp` — read an already owner-permitted current OTP code with exact expiry;
- `c6s:organize` — structure items, owner-authorized groups, fields, agent-use policy, and authorized encrypted file uploads;
- `c6s:request` — create one exact approval-gated process request and optionally wait without execution;
- `c6s:run` — execute one approved request, or wait for human approval before an explicitly authorized action.

There is deliberately no agent approval workflow. A human-controlled trusted
Cerberus app remains the only approval surface.

## Install

Install the stable CLI first:

```sh
brew install c6svault/tap/c6s-cli
```

Then add this repository as a marketplace and install the plugin:

```sh
codex plugin marketplace add c6svault/skills
codex plugin add c6s@c6s-skills

claude plugin marketplace add c6svault/skills
claude plugin install c6s@c6s-skills
```

The bundled local `c6s mcp` declaration is disabled by default. Plugin installation
does not log in, enroll or approve a device, connect a vault, reveal a value, or grant
access to an account.

For SSH/agent-only Keychain errors, `c6s:setup` distinguishes account expiry from
OS-store access. Use the ordinary selected profile and `doctor`; owner recovery
uses Apple's hidden terminal prompt only when necessary. There is no connection
daemon or session setup. No password capture, Keychain ACL relaxation, automatic
unlock or account reset is supplied. CLI v0.10.2 removes the unrequested connector
from v0.10.0–v0.10.1; use the current stable release.

CLI v0.10.4 supports short approved inputs without rewriting them. For these
inputs, child output is suppressed and the result still reports execution/exit
and one-time grant state. Skills 0.1.17 distinguish this protection from an input
validation failure and prohibit automatic payment/action retries. Creation and
execution errors identify the exact metadata reference without revealing values.

Skills 0.1.18 document CLI v0.10.5+ `attachment policy`: change an existing file's
agent policy without replacing its ID or re-entering its bytes. The workflow pins
the ready revision and preserves the private encrypted retry journal. Eligibility
changes remain separate from human approval and one-time execution.

Approval waiting is a normal CLI workflow for values, TOTP and private files:

```sh
c6s --profile PROFILE request wait REQUEST_ID --json
# Only when the exact action is already authorized after human approval:
c6s --profile PROFILE request wait REQUEST_ID --execute --json
```

Use one of these modes, not both as a fixed sequence. The skills explain supervised
process handles, the request’s actual approval and execution windows, result parsing,
safe timeout recovery and no automatic replay. No approval callback, persistent
daemon or agent-approval capability is introduced.

Skills 0.1.20 direct-code reads require CLI v0.11.0+ `otp get`/`otp policy` support
and updated native editing clients (macOS 0.7.0+ and iOS 1.0.0 build 56+). Existing fields
remain approval-only until an owner explicitly opts in. The new OTP skill never
enables access itself, never returns a setup key, and does not silently retry login
or payment attempts. Both direct reads and the existing confidential injection mode
remain available; MCP is unchanged.

Skills 0.1.21 route approval-required OTPs through `otp request` and bounded
wait/execute for an already authorized exact process. A denied direct read is not
a reason to abandon that path. Browser-only input needs owner code-read opt-in or
owner input, because a process injection approval does not return a code. Updated
native client previews call the control Allow agent code reads and offer Agent code
access for reviewing existing accounts together; deployment is tracked separately.

Skills 0.1.23 use current c6s.app product and documentation links. They support
CLI v0.11.3 configurable approval and execution windows.
Both built-in defaults are 15 minutes; per-request options override saved channel
defaults. Reading configuration does not approve a request or enable secret access.
Use compatible V4 approval clients; older clients reject V4 requests.

Skills 0.1.24 document bounded, profile-pinned read-only organization and member
metadata when the installed CLI exposes it. This does not switch a Team context,
enable shared vaults, or grant approval/execution authority. No new plugin tool or
mutation is added.

## License

The public agent workflow definitions are available under the [MIT License](LICENSE).
This does not license the c6s service, CLI, Cerberus applications, trademarks, or
private product source code.

## Feedback and security

Report workflow bugs and feature requests in
[c6svault/feedback](https://github.com/c6svault/feedback/issues/new/choose). Do not include
secret values, credentials, recovery material, or unredacted logs. Report suspected
vulnerabilities privately using the c6s
[security policy](https://github.com/c6svault/.github/blob/main/SECURITY.md).

Skills 0.1.26 require an official installed CLI with the value-free general
remote metadata correction (#115) for list/inspect; v0.11.12 Group-state metadata
remains available without protected field values. No legacy Context fallback.

Skills 0.1.25 add owner-authorized Group organization and explicit Ungrouped
candidate guidance. Group names remain protected encrypted values with
`never_agent`; Context is never a substitute. The dedicated CLI Group-state and
assignment commands are conditional on installed help, not a promise that a
released binary supports them. If unsupported or the native editor is locked,
report the boundary rather than guessing metadata or reassigning existing
groups. No agent approval, new custody or deletion behavior is introduced.

Skills 0.1.27 document shared signing credential inventory, app-specific profile
scope, existing exact references and coordination of metadata edits after active
approvals finish. No new credential access, generation or approval capability.
