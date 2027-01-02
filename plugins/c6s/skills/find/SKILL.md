---
name: find
description: Find items, fields, files and vaults in c6s, the user's password manager, without seeing any value. Use when a task needs a password, API key, certificate or other secret that the user keeps in c6s, or to get exact IDs, revisions and agent policies. Changes nothing.
---

# Find in c6s

Choose the account first and pin it in every command, as
[Profile binding](references/profiles.md) describes. `PROFILE` below is that profile's ID.
These commands show names and settings, never a value. They need no approval.

## Personal vault

- List items: `c6s --profile PROFILE item list --remote --json`
- Show one item: `c6s --profile PROFILE item inspect ITEM_ID --remote --json`
- List its files: `c6s --profile PROFILE attachment list ITEM_ID --json`

## Organization vaults

Each vault of an organization is named `ORGANIZATION_ID/VAULT_ID`, written `VAULT` here. An
item in it is `VAULT/ITEM_ID` in every command.

- List vaults and your role: `c6s --profile PROFILE org vault list --json`
- List items: `c6s --profile PROFILE item list --remote --vault VAULT --json`
- Show one item: `c6s --profile PROFILE item inspect VAULT/ITEM_ID --remote --json`
- List its files: `c6s --profile PROFILE attachment list VAULT/ITEM_ID --json`

A vault with `employee: true` is the user's own: nobody else in the organization uses it.

If the CLI has no key for a vault, ask the user to open that vault in c6s on their iPhone
once, then try again. Read [Organizations](references/organizations.md) for members, teams
and roles.

Never answer a question about one vault with an item of another. If the user names an
organization's item and it isn't there, say so.

## What another workflow needs

Hand over the profile, the item (with `VAULT/` for an organization), the field or file ID,
the current revision and the agent policy:

| Agent policy | Meaning |
| --- | --- |
| `reference_only`, `approved_injection` | A request may ask for it. The owner still approves each one |
| `never_agent` | The owner blocked it. Requests are refused |

An authenticator field is `totp_seed` and always `never_agent`, because its setup key never
leaves the owner's devices. An approved command can still get a code from it: use `c6s:otp`.
`otpCodeReadAllowed: false` is normal there.

## Items without a group

- Only items without a group: `c6s --profile PROFILE item list --remote --ungrouped --json`
- Every item's state: `c6s --profile PROFILE item list --remote --group-state --json`

Add `--vault VAULT` for an organization's vault. The state is `assigned`, `ungrouped` or
`invalid`. Group names stay hidden; don't guess them. `c6s:organize` assigns a group.

## Local items

Without `--remote`, `item list` and `item inspect` read an older store on this computer. It
is shared by all profiles and is not the user's vault. Use it only when the user means it.

## Limits

- Don't run `item reveal`, read vault files or the Keychain, or infer a value.
- Show the user what they asked for, not the whole vault. Titles and IDs are private too.
- Lookup changes nothing. For a `vault_active_item_conflict`, run only the two `item inspect`
  commands in `nextCommands`, after the check in
  [Returned commands](references/profiles.md#returned-commands), and report what differs.
  The user chooses a side; `c6s:organize` carries it out.
