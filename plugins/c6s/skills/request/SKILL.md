---
name: request
description: Ask the owner to approve one exact command that uses c6s secrets, files or one-time codes, from the Personal vault or an organization's, and optionally wait for the decision. Do not approve or run the request.
---

# Request with c6s

A request asks to run one exact command with named secrets. The owner sees the command, the
folder and the secrets on their iPhone and decides. You never see a value.

1. Pin the account as in [Profile binding](../find/references/profiles.md).
2. Get the exact item, field or file ID and the current revision with `c6s:find`. For a file,
   the state must be `ready`. An item in an organization's vault is
   `ORGANIZATION_ID/VAULT_ID/ITEM_ID`, and its files are always at revision 1. Stop if more
   than one item fits.
3. Settle the command: an absolute path to the program, its arguments and the folder. Don't
   wrap it in a shell or widen it beyond the task.
4. If the user hasn't already asked for exactly this, show them the command and which secret
   goes into which variable before you send it.
5. Create the request:

   ```sh
   c6s --profile PROFILE request create --summary SUMMARY --inject ITEM:FIELD_ID:REVISION:ENV --cwd /absolute/folder --json -- /absolute/executable ARGS
   ```

   | Need | Option |
   | --- | --- |
   | A value in a variable | `--inject ITEM:FIELD_ID:REVISION:ENV` |
   | A file, with its path in a variable | `--inject-file ITEM:FILE_ID:REVISION:ENV` |
   | A one-time code in a variable | `--inject-totp ITEM:FIELD_ID:REVISION:ENV` |

   Repeat an option for more. One request can mix Personal and organization items.
6. Report the request ID, the summary and when it expires. Don't claim that a notification
   arrived.
7. If the user wants the command to run after the approval, continue with `c6s:run`. To only
   wait, use `c6s --profile PROFILE request wait REQUEST_ID --json`. Read
   [Waiting](references/waiting.md) first.

For a code that you must type somewhere yourself, use `c6s:otp`. For signing credentials that
several apps share, read
[Shared credentials](../organize/references/shared-credentials.md).

## Times

The owner has 15 minutes to decide, and the command 15 minutes to start after that.
`c6s request config --json` shows the defaults. For one request, `--approval-ttl` and
`--execution-ttl` take `1s` to `24h`, before `--`. Change the defaults only if the user asks.

## When it fails

The CLI checks the references before it sends anything. The error names the one at fault:

| Error | What to do |
| --- | --- |
| `request_item_revision_unavailable` | Find the item again and use its current revision |
| `request_field_unavailable` | Inspect the item and use a field that it has |
| `request_input_policy_denied` | The owner blocked this field. Tell them. Don't change the policy to get through |
| `request_input_use_invalid` | An authenticator needs `--inject-totp`, other fields `--inject` |
| `request_input_empty` | The field is empty. The owner fills it in |

After an unclear answer, check `c6s --profile PROFILE request list --json` before you create
another request. Don't send the same request twice.

Only the owner can approve, in the c6s app. To withdraw an approved request, use
`c6s --profile PROFILE request end REQUEST_ID --json`.
