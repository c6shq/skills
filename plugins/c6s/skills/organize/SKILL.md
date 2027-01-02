---
name: organize
description: Create, change, group, move, share and delete c6s items and files, in the Personal vault or an organization's. Use when the user asks to save, rename, tidy, move or share something in c6s. Never asks for secrets in chat, reveals values or approves anything.
---

# Organize c6s

Pin the account as in [Profile binding](../find/references/profiles.md), and find the exact
item with `c6s:find` first. Change only what the user asked for.

`ITEM` is `ITEM_ID` in the Personal vault and `VAULT/ITEM_ID` in an organization's, where
`VAULT` is `ORGANIZATION_ID/VAULT_ID`. In an organization you need the `edit` or `manage` role
in that vault. Never use another vault because the intended one refuses.

## Create or change items

`item change` takes up to 8 items at once as JSON on standard input:

```sh
c6s --profile PROFILE item change --remote --input-stdin --json
c6s --profile PROFILE item change --remote --vault VAULT --input-stdin --json
```

```json
{"summary": "Add the build service", "changes": [
  {"title": "Build service", "kind": "api_credential", "group": "Work", "fields": [
    {"label": "Token", "kind": "concealed", "value": "..."}]},
  {"itemId": "ITEM_ID", "title": "New title", "fields": [
    {"field": "Password", "value": "..."},
    {"label": "Port", "kind": "text", "value": "5432"}]}
]}
```

An entry with `itemId` edits that item. In `fields`, `field` names an existing field by label
or ID, and an entry without it adds one. What you leave out stays as it is.

For one thing at a time:

| Change | Command |
| --- | --- |
| New empty item | `c6s --profile PROFILE item create --remote --yes --kind KIND --title TITLE --json`. In an organization, replace `--yes` with `--vault VAULT` |
| One value | `c6s --profile PROFILE item set ITEM --remote --field FIELD --value-stdin --json`. For a new field add `--create-field --kind KIND` |
| Title or kind | `c6s --profile PROFILE item edit ITEM --remote --title TITLE --json` |
| Agent policy of a field | `c6s --profile PROFILE item policy ITEM --remote --field FIELD --agent-policy POLICY --json` |
| Delete, with its files | `c6s --profile PROFILE item delete ITEM --remote --yes --json` |

Item kinds: `login`, `api_credential`, `secure_note`, `identity`, `certificate`, `ssh_key`,
`database`, `custom`. Field kinds: `text`, `concealed`, `multiline`, `url`, `email`, `phone`,
`date`, `boolean`, `public_key`, `private_key`, `totp_seed`.

### When it asks for an approval

Changes in an organization's vault need none. In the Personal vault, the CLI decides by
itself, and some changes wait for one approval on the owner's iPhone. Read `state`:

| `state` | Meaning |
| --- | --- |
| `saved`, `approved` | Done |
| `unchanged` | It was already so |
| `pending` | You used `--no-wait`. Continue with `c6s --profile PROFILE request wait REQUEST_ID --json` |

Say that an approval is waiting. After an error, inspect the item before you try again, so
that you don't create it twice.

### Values

- Send a value only through standard input, from the program or file that has it. Never put
  it in an argument, a temporary file, a log or the chat.
- Don't write a value into the JSON yourself. Let the program that has or makes the value build
  the JSON and pipe it to `c6s`, so that you don't see it. For a new password, pipe a random
  generator the same way.
- If only the user has the value, ask them to enter it in the c6s app or to run the command
  themselves.
- `--value-stdin` keeps every line ending. Use `printf %s`, or `--strip-final-newline` for a
  text file.
- Check a change with `item inspect`, never by revealing the value.

### Agent policy

`reference_only` and `approved_injection` let an agent ask for the field, with an approval
each time. `never_agent` blocks it. Change a policy only when the user asks for that, never
because a request was refused. An authenticator stays `never_agent`; an approved
command can still get a code through `c6s:otp`.

## Groups

Set the group of a new item with `group` in `item change`. For an existing item without one,
send the name on standard input:

```sh
c6s --profile PROFILE item group ITEM --remote --expected-revision REVISION --name-stdin --json
```

Group names are hidden from you, so use a name that the user gave or that clearly fits what
they asked for. An item that already has a group is refused: the user changes it in the app.
Group only the items the user meant.

## Move an item

```sh
c6s --profile PROFILE item move ITEM_ID --revision REVISION --from VAULT --to VAULT --json
```

Write `personal` for the Personal vault. The iPhone asks once. The item and its files get new
IDs, so requests, scripts and notes that use the old ones must change. Say who will be able to
open the item in the new vault.

## Share a copy

Only when the user names who gets it:

```sh
c6s --profile PROFILE item share ITEM_ID --email person@example.com --json
```

After an approval on the iPhone you get a link. The person opens it with a code mailed to
their address. The copy has every field, opens once and ends after a day, unless you set
`--field`, `--views` or `--expires-in`. This works for Personal items. Give the link to the
user, and send it yourself only if they asked for that. They stop a share in the c6s app.

## Files

Read [Files](references/attachments.md). For credentials that several apps use, read
[Shared credentials](references/shared-credentials.md).

## Vaults, people and teams

Read [Organizations](../find/references/organizations.md).

## Items on this computer only

Without `--remote`, `item` commands change an older store on this computer, shared by all
profiles. Use it only if the user means it. `c6s --profile PROFILE vault upload --item
LOCAL_ITEM_ID --yes --json` copies one such item into the Personal vault. Without `--item` it
copies all of them, so do that only if the user asked for all.

If an upload stops at a deleted item or a `vault_active_item_conflict`, nothing was
overwritten. Show the user the two sides and let them choose. Then run the exact command that
the CLI printed, `vault reconcile` or `vault resolve`, after the check in
[Returned commands](../find/references/profiles.md#returned-commands).
