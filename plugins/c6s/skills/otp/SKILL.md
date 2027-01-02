---
name: otp
description: Put a one-time code from a c6s authenticator into one approved command. Use when a program that you start asks for a code that the user keeps in c6s. The code is never shown to you.
---

# One-time code for a command

Every code needs an approval on the owner's iPhone. c6s makes a fresh one when the approved
program starts and puts it into that process.

1. Find the item and its `totp_seed` field with `c6s:find`, and pin the account as in
   [Profile binding](../find/references/profiles.md). An item in an organization's vault is
   `ORGANIZATION_ID/VAULT_ID/ITEM_ID`.
2. Settle the command by the rules of `c6s:request`: an absolute path, exact arguments, no shell.
3. Ask for it:

   ```sh
   c6s --profile PROFILE otp request --summary SUMMARY --inject ITEM_ID:FIELD_ID:REVISION:ENV --json -- /absolute/executable ARGS
   ```

4. Continue with `c6s:run`.

If the command needs a password or a file too, use `c6s:request` with `--inject-totp` for the
code, so that one approval covers all.

Never ask for the setup key, and don't make a program print the code. If a sign-in fails, don't
repeat it by yourself.
