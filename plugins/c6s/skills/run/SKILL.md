---
name: run
description: Run one approved c6s request once, or wait for the owner's approval and then run it when the user wanted that exact action. Do not create, approve, widen or repeat requests.
---

# Run with c6s

1. Pin the account as in [Profile binding](../find/references/profiles.md).
2. Inspect the request: `c6s --profile PROFILE request inspect REQUEST_ID --json`. Program,
   arguments, folder, and every item, file and variable must match what the user wants now.
   Stop if anything differs.
3. Run it once:

   | State | Command |
   | --- | --- |
   | Waiting for the owner, and the user wants it to run after the approval | `c6s --profile PROFILE request wait REQUEST_ID --execute --json` |
   | `grantState: available` and `effectiveState: executable` | `c6s --profile PROFILE request execute REQUEST_ID --json` |
   | Rejected, expired, used or missing | Stop and say so |

   Read [Waiting](../request/references/waiting.md) before you wait.
4. Report `exitCode` and what the command did.

This is the same for values, files and one-time codes, Personal or from an organization. Only
the CLI that created a request can run it.

A request that isn't a command ends differently. Read the codes of an OTP session with
`c6s:otp`, and get an organization's result with
`c6s --profile PROFILE org result REQUEST_ID --json`.

## One approval, one run

- The approval is used up when the command starts, also if the command fails. Don't run it
  again, and don't repeat a payment or another action to see its output.
- If it is unclear whether the command started, inspect the request and report that you are
  not sure.
- `outputSuppressed: true` means that a very short secret was used and the output was hidden.
  It is not a failure. Check the result another way that the user allowed.

## Protect the secret

c6s starts the program without a shell, puts files into a private temporary folder and removes
them afterwards, and replaces the exact secret in the output. A program can still change a
secret or send it elsewhere, so the program and its arguments are what matters.

Never use `item reveal`, and don't make a program print a secret or a code.

A failed command doesn't sign you out. If the Keychain or keyring can't be read, use
`c6s:setup`.
