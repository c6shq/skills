---
name: find
description: Find and inspect c6s organization coordination, vault item, group-state and encrypted-attachment metadata without revealing protected values. Use to locate local or remote items, fields, files, policies, and exact revisions; do not retrieve plaintext or create approval requests.
---

# Find in c6s

Confirm the intended account and whether the task needs the local encrypted vault or
the connected remote Personal vault. Follow [Profile binding](references/profiles.md):
choose `PROFILE` once and pin it in every account-specific command. Do not switch the
shared default. Prefer JSON output for exact identifiers.

For an explicitly requested organization or membership lookup, follow the
[read-only organization coordination boundary](references/profiles.md#organization-coordination-is-not-vault-authority).
Organization metadata does not select a Team vault. Stop rather than falling
back to Personal or local metadata when the intended item is in a Team.

- List local metadata with `c6s --profile PROFILE item list --json`.
- For synchronized metadata, first apply [hosted metadata read compatibility](references/profiles.md#hosted-metadata-read-compatibility). Only after the corrected official CLI is installed, use `c6s --profile PROFILE item list --remote --json`.
- Inspect an exact local item with `c6s --profile PROFILE item inspect <item-id> --json`.
- Inspect an exact remote revision using the same corrected official CLI with
  `c6s --profile PROFILE item inspect <remote-item-id> --remote --json`.
- List one remote item's encrypted-file metadata with
  `c6s --profile PROFILE attachment list <remote-item-id> --json`; this returns IDs, revisions,
  filenames, media types, sizes, states, and policies, never file contents.

## Find Ungrouped candidates without reading group names

For item-list organization, Group is an encrypted protected field with the
reserved role `item_group` and policy `never_agent`. Context is not Group and
can contain sensitive material. Never read Context, reveal a group value,
decrypt or scan private vault files, or infer a missing group from a title,
label, a generic field list, or unavailable metadata.

Check the actual installed `c6s version` and `c6s help item list` first.
The dedicated Group-state flags were released in v0.11.12; older or
different installed clients may lack them. Only when the installed help explicitly supports the corresponding
flag and the connected Personal vault is supported:

- `c6s --profile PROFILE item list --remote --ungrouped --json` returns only
  items with an explicitly absent Group role.
- `c6s --profile PROFILE item list --remote --group-state --json` differentiates
  the metadata states `assigned`, `ungrouped`, and `invalid`.

Use only ID, title, kind, revision and groupState from this narrow projection.
An unknown, unavailable, invalid, malformed, or duplicate group is not
Ungrouped. Do not fall back to a generic list/inspect to infer it. Report
candidate counts or only the requested metadata, not a full vault dump.
Find never assigns a group. Hand an explicitly selected Ungrouped candidate
and its exact observed revision to `c6s:organize`. Existing group names are
chosen by the owner via the native Group control or an explicit owner-provided
name; do not enumerate or expose their protected values. If installed CLI
support is missing, use the unlocked native owner UI for the intended lookup
or report that it is unavailable. A locked app stays locked until the owner
unlocks it; never bypass the lock or substitute a different account.

Filter returned metadata to the user's need instead of opening every item. Treat
titles, account aliases, item IDs, field IDs, and revisions as protected
metadata. Context is a potentially protected arbitrary field value, not safe display
metadata; never obtain it from a legacy list.

Never run `item reveal --show`, read encrypted vault files directly, inspect
Keychain entries, or infer a value from surrounding metadata. Never upload, mutate,
request, approve, or execute as part of a lookup.

Legacy imported local IDs can differ from their server IDs. When another workflow
needs a remote reference, use the ID returned by the remote list and verify the
field ID, agent policy, and revision from the remote inspect result.

For TOTP, newer remote inspection reports `otpCodeReadAllowed` explicitly.
Absent/unknown `otpCodePolicy` never permits direct reads, but approval-bound OTP
injection remains available for eligible seeds. Hand off to
[OTP routing](../otp/references/routing.md) instead of concluding that OTP use
is unavailable. Lookup itself does not create a request or read a code.

For `vault_active_item_conflict`, validate the exact local and remote `item inspect`
commands returned in the error's `nextCommands` against the profile-binding rules
before use. Missing, duplicate, or mismatched profile selectors are a stop condition;
do not repair or execute those commands. Report only the protected metadata
needed to distinguish branches. Do not reproduce the upload, run reconciliation, or
turn the lookup into a branch-selection mutation. If the user later makes an explicit
branch choice, return control to `c6s:organize`; this read-only skill never runs the
resolution command itself.
