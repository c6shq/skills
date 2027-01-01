# Organizations

An organization has vaults, people and teams. What you can do in a vault follows your role
in that vault, not your role in the organization:

| Vault role | Can |
| --- | --- |
| `view` | See items and ask to use them |
| `edit` | Also create, change and delete items |
| `manage` | Also decide who is in the vault |

Being an `owner`, `admin` or `member` of an organization opens no vault by itself.

## Read, without an approval

```sh
c6s --profile PROFILE org list --json
c6s --profile PROFILE org vault list ORGANIZATION_ID --json
c6s --profile PROFILE org team list ORGANIZATION_ID --json
c6s --profile PROFILE org members list ORGANIZATION_ID --json
```

Names and member IDs are private. Read and show only what the task needs.

The list of organizations has the Personal one too. Its items are named by their ID alone,
without a vault.

## Use an organization's item

`c6s:request`, `c6s:run` and `c6s:otp` take `VAULT/ITEM_ID` like a Personal item. The person
who asks approves on their own iPhone; no manager has to. One request can use items of
several vaults.

## Change an organization

Only when the user asked for exactly this change. Each asks for one approval on the iPhone:

```sh
c6s --profile PROFILE org vault create ORGANIZATION_ID NAME --json
c6s --profile PROFILE org vault rename VAULT NAME --json
c6s --profile PROFILE org vault remove-person VAULT USER_ID --json
c6s --profile PROFILE org vault add-team VAULT TEAM_ID --role view --json
c6s --profile PROFILE org vault remove-team VAULT TEAM_ID --json
c6s --profile PROFILE org team create ORGANIZATION_ID NAME --json
c6s --profile PROFILE org team rename ORGANIZATION_ID/TEAM_ID NAME --json
c6s --profile PROFILE org team delete ORGANIZATION_ID/TEAM_ID --json
c6s --profile PROFILE org team add-person ORGANIZATION_ID/TEAM_ID USER_ID --json
c6s --profile PROFILE org team remove-person ORGANIZATION_ID/TEAM_ID USER_ID --json
```

Say who gains or loses access before you ask. After someone loses access, remind the user to
change the passwords that person knew. With `--no-wait`, collect the result later with
`c6s --profile PROFILE org result REQUEST_ID --json`, once and within an hour of the approval.

Inviting someone, adding one person to a vault and giving a vault a new key are done in the
c6s app.
