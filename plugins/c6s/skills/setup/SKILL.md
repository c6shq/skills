---
name: setup
description: Install or update the c6s command line tool, sign in, connect this computer to a c6s account, or find out why c6s doesn't work. Use when c6s is missing, signed out or failing. Never approves a device or weakens Keychain protection.
---

# Set up c6s

c6s runs on the user's own computer, and the user approves on an iPhone. If you work in a cloud
session instead, c6s can't be used: say so and stop.

Run `c6s version` and `c6s profile list --json` first. Do only what is missing.

## Install or update

If `c6s` is missing or older than v0.21, tell the user, show the command and install only after
they agree. On a Mac with Apple Silicon and macOS 14 or later:

```sh
brew install c6svault/tap/c6s
brew upgrade c6svault/tap/c6s
```

For a Mac without Homebrew and for the Ubuntu x86_64 preview, follow
[Install](https://github.com/c6svault/cli#install).

## Connect this computer

The account and its first trusted device are made in the c6s app on an iPhone. A user without
it finds it at [c6svault.com](https://c6svault.com). Then:

1. The user signs in through the browser: `c6s login --name NAME`. Google is the default;
   add `--provider apple` for Apple.
2. Take the new profile's ID from `c6s profile list --json` and use it as `PROFILE`, as in
   [Profile binding](../find/references/profiles.md).
3. Register the CLI: `c6s --profile PROFILE device enroll --json`.
4. Stop while it is `pending`. The user approves this CLI in the c6s app on their iPhone. You
   can't, and must not look for a way around it.
5. When `c6s --profile PROFILE device remote-status --json` says `trusted`, connect the vault:
   `c6s --profile PROFILE vault connect --json`.
6. Check it: `c6s --profile PROFILE item list --remote --json`. Report that it works, not
   the list.

An organization's vault opens in the CLI after the user has opened it once in c6s on their
iPhone.

Change the default profile only if the user asks. Scripts name their profile instead.

## MCP server

These skills don't need it. `c6s --profile PROFILE mcp` is a local server for one profile, which
the plugin doesn't add. Only if the user asks for it, add it with the client's own command, for
example `claude mcp add c6s -- c6s --profile PROFILE mcp`. `codex` and `grok` take the same
arguments. Use the absolute path of `c6s` if the client may not have it in its `PATH`.

## When something fails

Find the cause before you change anything, in the program where it fails:

```sh
type -a c6s
c6s version
c6s doctor --json
c6s --profile PROFILE whoami --json
c6s --profile PROFILE device remote-status --json
c6s --profile PROFILE vault remote-status --json
```

| What you see | What to do |
| --- | --- |
| A command from these skills is missing | The CLI is old, or an old copy comes first in `PATH`. Offer to update |
| The session ended | The user signs in again with `c6s login` |
| Keychain or keyring can't be read | See below. This is not a logout |
| Network or service error | Try again later. Don't sign in again or remove anything |
| The CLI has no key for an organization's vault | The user opens that vault once in c6s on the iPhone |
| `vault_key_mismatch` | Stop. The stored key differs from the server's, and nothing was changed. Don't reconnect or remove keys |
| `vault_item_document_invalid` | Update the CLI. Don't delete the item |
| `vault_item_decryption_failed` | Report the item ID and revision. Don't delete the item or change keys |

Never fix a problem by deleting a profile, a device, an item or a vault.

### Keychain or keyring

`c6s doctor` shows the state of the store without reading a secret. A good report doesn't
prove that signing in works.

1. Ask whether c6s works in the user's own terminal.
2. If it fails there too on a Mac, the user runs `/usr/bin/security unlock-keychain` and then
   `c6s whoami` in that terminal. The password goes only into Apple's prompt, never into chat,
   an argument, a variable or a file. On Ubuntu the user unlocks the keyring in their desktop
   session.
3. Try the command that failed once more where it failed, and report the result. Another
   terminal that works proves nothing about this one.
4. If only the background program fails, look at how it was started. Restarting it can
   interrupt other work, so ask first.

Don't repeat unlocking or signing in. Don't loosen Keychain access, turn off locking or copy
credentials elsewhere.

## Remove access

For a lost or stolen computer, the user removes that device in the c6s app.

To remove this CLI from the account, only when the user asks:
`c6s --profile PROFILE device revoke --yes --json`. It ends the session and removes this
profile's vault access here. Other profiles and the items stay.
