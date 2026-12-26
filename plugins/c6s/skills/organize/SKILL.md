---
name: organize
description: Create and organize c6s vault items, owner-authorized groups, semantic fields, encrypted file uploads, and agent policy. Use for explicit vault mutations; do not ask for secrets in chat, reveal values, or approve their use.
---

# Organize c6s

Follow [Profile binding](../find/references/profiles.md): choose `PROFILE` once and
pin it in every account-specific command, including verification and retries. Do not
switch the shared default. Inspect the selected account, local vault status, the
current item, and the installed `c6s help item` surface before mutation. Apply the
[hosted metadata read compatibility](../find/references/profiles.md#hosted-metadata-read-compatibility)
gate to every remote readback and field-policy lookup. Preserve
unrelated fields and revisions; the profile selector does not isolate the legacy
local vault. A Team membership does not grant vault write authority. Stop if
the intended vault is a Team vault; never substitute Personal or local storage.

Supported item kinds are `login`, `api_credential`, `secure_note`, `identity`,
`certificate`, `ssh_key`, `database`, and `custom`. Supported semantic field kinds
are `text`, `concealed`, `multiline`, `url`, `email`, `phone`, `date`, `boolean`,
`public_key`, and `private_key`.

## Group new items and clean up Ungrouped

Prefer the owner's existing Group names for clearly related items when those
names are available through the unlocked native owner Group control or explicit
owner instruction. Do not create parallel groups merely because spelling is
uncertain. For a newly created item or an explicitly requested Ungrouped
cleanup, use only the authorized non-secret purpose/title/kind and owner-chosen
group name. If the purpose is clear and the request authorizes organization,
choose a sensible non-sensitive label within that scope; otherwise ask which
existing group the owner wants, or leave the item Ungrouped. Do not group items
outside the requested set.

Group is an ordinary encrypted V2 text field with reserved role `item_group`,
protected sensitivity and `never_agent`. The name is a protected value, not
agent-readable metadata. Context is not Group: never read or repurpose Context,
reveal group values, enumerate the decrypted group inventory, or create a
generic field named Group or Context as a workaround. Use only an owner-provided
name or one selected by the owner in the native Group UI; do not export or log
group names. The native editor trims names, allows one line, and limits them to
40 characters and 128 UTF-8 bytes.

Check `c6s version`, `c6s help item list` and `c6s help item group` first.
The dedicated group commands were released in v0.11.12; older or different
installed clients may lack them. Only use an installed command whose help explicitly advertises the
exact flags below for the chosen Personal vault/profile; legacy local V1 is
unsupported. Do not use a generic mutation, an old item list, or a guessed
revision as a fallback.

1. Use `c6s --profile PROFILE item list --remote --ungrouped --json` for
   explicitly Ungrouped candidates. Optional
   `c6s --profile PROFILE item list --remote --group-state --json` provides
   assigned/ungrouped/invalid metadata without their names. A missing role must
   be positively classified as Ungrouped; unknown, invalid, malformed or
   duplicate Group roles are stop conditions, not cleanup candidates.
2. For a newly created remote item, use its exact returned hosted ID and fresh
   Ungrouped revision, not the local ID or title. For cleanup, use the exact
   remote item ID and revision shown by the scoped metadata projection.
3. Pass only the authorized group name via stdin to
   `c6s --profile PROFILE item group ITEM_ID --remote --expected-revision CURRENT_REVISION --name-stdin --json`.
   Never put the name in argv, chat, logs or a temporary plaintext file. This
   assigns one explicitly Ungrouped item; it is not permission to overwrite,
   rename or clear an existing group.
4. Verify via `c6s --profile PROFILE item list --remote --group-state --json`
   that the exact ID is assigned at the expected next revision. Verify
   presence/state only, never the protected group value. Preserve all other
   fields, policies and existing group assignments. If the revision changes,
   metadata is unavailable, the result is invalid, or an outcome is uncertain,
   stop that item and report it; do not automatically retry, reassign, delete
   or recreate.

When the installed CLI lacks the exact dedicated flags, use the native owner
Group control if the owner has unlocked it and authorized the operation; the
same exact item, selected group and scope still apply. Existing-name discovery, rename, clear and malformed-group remediation belong
to that owner-controlled editor and require explicit scope. The dedicated CLI
may reuse an explicitly owner-provided existing name for an Ungrouped item. A locked app is a real stop: ask the owner
to unlock when needed, without requesting passwords or bypassing the lock.
Never use a different profile, Team vault, direct encrypted-file edits or
plaintext secret access to finish an Ungrouped list.

## Shared operational credentials

For signing or other credentials reused by multiple authorized apps, follow
[Shared credential inventory](references/shared-credentials.md). Coordinate
metadata edits with active dependent requests; reuse existing exact references
rather than duplicating secret material.

## Mutation boundary

For an explicit owner request to allow/revoke direct OTP code reads, first inspect
`c6s help otp policy` and the exact remote field/revision. Use
`c6s --profile PROFILE otp policy ITEM_ID --field FIELD_ID --revision CURRENT_REVISION
--code-policy allow_read|approval_required --yes --json` with the owner's chosen
policy, then verify metadata only. Keep the seed `secret` and `never_agent`.
`allow_read` permits repeated derived-code reads until revoked, unlike one action
approval; explain that consequence before enabling when not already explicit.
Never enable access merely to repair a denied `otp get`, rewrite the seed, or retry
a revision conflict. Upgrade all editing clients before the first opt-in. No real
OTP needs to be retrieved to verify a policy edit.

For an explicit file backup/upload or existing attachment policy change, read
[Encrypted attachments](references/attachments.md).
Check the installed help first; upload support starts in CLI v0.9.19. This path uses
an authorized existing local file without reading its contents into the conversation.
Existing-file policy editing requires v0.10.5+ and `attachment policy` help. Do not
delete/re-upload or use `item policy` for an attachment.

- Create structure with `c6s --profile PROFILE item create --kind <kind> --title <title>`.
- Add or replace one field through `c6s --profile PROFILE item set <item-id> --field <label>
  --value-stdin --kind <kind> --agent-policy <policy>`.
- Change only an existing field's agent policy through `c6s --profile PROFILE item policy <item-id>
  --field <label-or-id> --agent-policy <policy>`. This preserves the field identity,
  kind, sensitivity, and encrypted value; do not use `item set` merely to change a
  policy.
- For an existing connected remote item, use its remote ID and add `--remote`. The
  CLI reads the latest encrypted revision, changes one policy, and fails closed on a
  concurrent write. Never lower local revisions or use `vault upload` as a conflict
  override.
- Use `reference_only` by default. Use `approved_injection` only when the user wants
  the exact field eligible for a separately approved action. Use `never_agent` when
  an agent must not use it.
- Never put a secret in argv, a temporary plaintext file, logs, or chat. If a value
  is not already available through an authorized local input channel, hand the stdin
  entry step to the user rather than asking them to paste it into the conversation.
- Read the item back with `c6s --profile PROFILE item inspect <item-id> --json`
  (add `--remote` for the remote item only with the corrected official CLI);
  otherwise use the exact owner-native verification. Never verify a mutation by revealing it.
- A missing field is not a policy edit. Add it once through the authorized stdin
  path, then keep later policy changes value-preserving.

Remote upload is a separate external mutation intended only for an explicit initial
local-to-hosted import. It is not continuous or bidirectional sync. For one item,
check that installed `c6s help vault upload` exposes `--item`,
then use `c6s --profile PROFILE vault upload --item <exact-local-item-id> --yes --json`. Resolve the ID
through value-free inspection; title/wildcard selection is not supported. It reads
only that local item, preserves its policies, and leaves unrelated local items and
binding receipts untouched. Verify `localItemId`, `localItems: 1` and uploaded or
unchanged counts, then inspect the resulting remote metadata. If the installed CLI
lacks `--item`, stop for an upgrade; never silently broaden a one-item request to a
whole-vault import. Use `c6s --profile PROFILE vault upload --yes` only for an explicitly requested
whole-vault initial import. Use the dedicated remote policy mutation when the
requested difference is exactly one field policy.

The upload plan reads active items and deletion tombstones before any write. A
matching selected-item tombstone must stop the complete plan (the one selected
item, or the whole batch when no selector was given). Never delete/recreate an item,
lower a revision, retry a 409, or choose a branch implicitly. If the user explicitly
wants to preserve the local item as a new hosted item, inspect `c6s help vault
reconcile` and validate the exact recovery command printed by `vault upload` against
the profile-binding rules before use. A missing, duplicate, or mismatched profile
selector is a stop condition; do not repair or execute the command. It
must bind the local item ID and currently observed tombstone revision and include
both `--keep-local-as-new` and `--yes`. A revision mismatch is a new stop condition.
The recovery creates a new hosted ID, preserves the tombstone, never prints a value,
and must be verified through value-free remote metadata.

If upload reports `vault_active_item_conflict`, stop before mutation. This is an
active hosted branch, not a recoverable tombstone. Validate the exact local and
remote value-free inspect commands in `nextCommands` against the profile-binding
rules before use; never run `vault reconcile`,
repeat upload, or infer which protected value differs. If the user explicitly chooses
the hosted branch, inspect `c6s help vault resolve` and run only the exact
`resolutionCommands.keepRemote` command emitted for that conflict after the same
profile validation. Missing, duplicate, or mismatched profile selectors are a stop
condition; do not repair or execute those commands. It must bind the
local ID, hosted ID, and reviewed hosted revision and include `--keep-remote`,
`--preserve-local-as-copy`, and `--yes`. Never reconstruct or shorten it. Afterward,
verify through value-free local and remote metadata that the local loser exists under
a fresh ID with `syncDisposition=local_only_conflict_copy`, the reviewed hosted
revision is unchanged, and the result reports `hostedWritesApplied: 0`. A moved
branch, missing command, or unsupported CLI version is a new stop condition.

Deletion and field removal require explicit target confirmation and the CLI's
`--yes` flag. This skill never approves a device, action request, or OTP request.
