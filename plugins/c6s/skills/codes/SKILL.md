---
name: codes
description: Read one-time codes from a c6s authenticator for a limited time after the user approves, to type into a sign-in form. Use when a form in a browser asks for a code that the user keeps in c6s. Never reveals the setup key or approves the session.
---

# Read one-time codes with c6s

Here you see the code itself, so use it only for a form or another place that you type into. For
a program that you start, use `c6s:otp`, which never shows you the code.

Find the item and its `totp_seed` field with `c6s:find`, and pin the account as in
[Profile binding](../find/references/profiles.md). An item in an organization's vault is
`ORGANIZATION_ID/VAULT_ID/ITEM_ID`.

1. Ask for a session, no longer than the task needs:

   ```sh
   c6s --profile PROFILE otp session ITEM_ID --duration 5m --summary SUMMARY --json
   ```

   Add `--field FIELD_ID` if the item has more than one authenticator.
2. Tell the user what to approve, and wait for the decision:

   ```sh
   c6s --profile PROFILE request wait REQUEST_ID --json
   ```

   Don't add `--execute`; a session runs nothing.
3. Read the code right before you enter it:

   ```sh
   c6s --profile PROFILE otp get REQUEST_ID --json
   ```

   Use `code` as text, because it can start with zeroes. It is valid until `expiresAt`, and
   the session until `sessionExpiresAt`. You can read again while the session lasts.
4. End the session when you are done:

   ```sh
   c6s --profile PROFILE request end REQUEST_ID --json
   ```

Only the CLI that asked for a session can read its codes.

## Handle a code like a password

- Enter it only where the user wanted it. Keep it out of your messages, logs, files and
  other tools.
- If a code runs out before you submit it, read a new one. Don't submit a failed sign-in or
  payment again by yourself.
- Never ask for the setup key, and don't print a code from an approved program to get
  around a session.

## When it fails

| Error | What to do |
| --- | --- |
| `otp_session_pending` | Keep waiting for the approval |
| `otp_session_rejected` | Stop. The owner said no |
| `otp_session_ended` | The time is over or the item changed. Ask for a new session only if the task still needs one |
| `otp_session_required` | You used an item ID. `otp get` takes the request ID of a session |
| `otp_policy_removed` | `otp policy` and standing code access no longer exist. Ask for a session |
| `otp_field_ambiguous` | Name the field with `--field` |
| `otp_vault_unavailable` | The message says why. Often the user must open that vault in c6s on the iPhone once |
