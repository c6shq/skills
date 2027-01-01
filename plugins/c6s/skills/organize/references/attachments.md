# Files

A file belongs to an item. `ITEM` is `ITEM_ID`, or `VAULT/ITEM_ID` in an organization's vault.
Use files for certificates, key files, configuration and other things that a program needs as
a file.

## Upload

```sh
c6s --profile PROFILE attachment upload ITEM --file /path/to/file --json
c6s --profile PROFILE attachment list ITEM --json
```

The CLI reads and encrypts the file itself. Don't print it or copy it first, and upload only
files the user meant. It takes regular files up to 16 MiB, no links or folders.

The policy is `reference_only`, so an agent can ask for the file with an approval. Add
`--agent-policy never_agent` for a file that no agent should use. `--name` and `--media-type`
change what the vault shows.

The upload is done when the list shows the file as `ready`.

## Change or delete

| | Personal vault | Organization's vault |
| --- | --- | --- |
| Policy | `c6s --profile PROFILE attachment policy ITEM_ID FILE_ID --revision REVISION --agent-policy POLICY --json` | Not possible. Upload the file again with the other policy |
| Delete | `c6s --profile PROFILE attachment delete ITEM_ID FILE_ID --revision REVISION --yes --json` | The same with `VAULT/ITEM_ID` and revision 1 |

A new policy gives the file a new revision, so use that one in the next request. A CLI that
holds no vault key can't change the policy of a Personal file: the user does it in the app.

A deleted file can't be restored. Delete only what the user named.

## After an interruption

Upload and policy changes save an encrypted journal and print its path. If the connection broke
or the result is unclear, continue with that journal:

```sh
c6s --profile PROFILE attachment upload --resume /path/to/journal.json --json
c6s --profile PROFILE attachment policy --resume /path/to/journal.json --json
```

Use the one that matches. Starting over with `--file` would add a second copy. Stop on any
other error, such as `attachment_conflict`. Keep the journal until the file is `ready`, and
don't share it.
