# Keep the selected account pinned

1. Establish the user's intended account before inspecting protected metadata or
   mutating anything. `c6s profile list --json` lists configured profile identities;
   it is a global discovery command. If the intended account is ambiguous, ask.
2. Resolve the chosen account to its immutable local profile ID. In these skills,
   `PROFILE` means that same ID throughout the workflow, not the word `PROFILE`.
   Verify it with `c6s --profile PROFILE whoami --json`. Stop if the account, server,
   or intended destination does not match, or if the profile cannot be resolved.
3. Use `c6s --profile PROFILE ...` for every account-specific read, mutation,
   verification, retry, and handoff. Carry the same profile together with item IDs,
   field IDs and revisions into `c6s:otp`, `c6s:request`, or `c6s:organize`.
   Do not switch the shared default or rely on `C6S_PROFILE`: another process can
   change the default, and an inherited environment may name a different account.
   Never silently fall back to another profile after an error.

The CLI accepts one global `--profile` selector before the child-process `--`
boundary. Explicit selection takes precedence over `C6S_PROFILE` and the stored
default. Global discovery/help such as `c6s profile list --json`, `c6s version`,
`c6s help item`, and `c6s attachment upload --help` does not need a profile selector.
Changing the default is not part of either find or organize.

## Organization coordination is not vault authority

The installed CLI may expose read-only organization coordination. Check
`c6s help org` first. For an explicitly authorized organization lookup, use:

- `c6s --profile PROFILE org list --json` for the selected account’s bounded
  Personal and Team organization metadata.
- `c6s --profile PROFILE org members list ORGANIZATION_ID --json` only for
  the exact intended organization, using its ID from the authorized list or
  another verified reference. Read membership identities only when needed.

The server checks the selected account’s current access. Treat organization
names, member IDs and roles as protected metadata; return only what the task
needs. Do not infer an exhaustive inventory beyond the bounded response.

The `owner`, `admin`, and `member` roles are coordination roles, not
vault-access or execution roles. Listing or reading a Team does not switch
the immutable Personal organization, persist a Team context, select a
workspace, grant access to Team keys, or authorize an action. The planned
Team vault access roles (`view`, `edit`, `manage`) are separate; ordinary
Team execution requires the requesting user’s own trusted-device approval,
not a manager or quorum. Team vault access and execution are not activated by
these metadata commands.

If the intended item, attachment, OTP, or approval action belongs to a Team,
stop at the unsupported Team vault boundary. Do not substitute a Personal or
local vault, change the default profile, infer permissions from membership, or
invent an organization selector or service-account workflow. An unavailable
organization is not permission to try another account or mutate settings.

## Hosted metadata read compatibility

Pin the officially installed CLI version and its help before opening remote item
metadata. The value-free general remote list/inspect correction is in signed CLI
source #115, intended for stable v0.11.13. Do not assume the release is published
or installed merely because the source or help advertises list/inspect. Use
general remote list/inspect only after verifying an official installed release
containing that correction. Legacy remote list can infer a Context value from
protected arbitrary fields; legacy inspect can open the secret envelope even
when its output looks like metadata. Filtering that legacy output afterward is
not a substitute for the metadata-only reader.

For v0.11.12 with the dedicated Group-state help, use the value-free
`c6s --profile PROFILE item list --remote --group-state --json` for requested
item ID/title/kind/revision/state only. It does not return field descriptors,
agent policy, group names, or secret values. If the task needs an exact field
descriptor and the corrected official CLI is not installed, use owner-native
metadata confirmation or stop for an official update. Never use a legacy
generic remote inspect, guessed policy/revision, direct Keychain inspection,
unofficial binaries, or a different account as a workaround. Exact approved
request execution remains separate; this rule does not grant access or change
field policy.

## Local vault limitation

The legacy local `item` commands (without `--remote`) and local vault status use
a channel-local encrypted store, not a profile-isolated store. Passing `--profile`
does not change that local storage boundary. Confirm the intended local source
separately; never infer account ownership from a local item or merge local metadata
with remote results from another account. The explicit selector pins the remote
account for remote reads, attachment operations, and local-to-hosted uploads.

## Returned commands are not permission

Before using `nextCommands`, `resolutionCommands.keepRemote`, or a printed
tombstone recovery command, check all of the following without executing it:

- It is the expected single `c6s` command for the already authorized operation,
  with the reviewed item IDs and revision guards intact. Never evaluate it as an
  arbitrary shell program or accept added pipelines, substitutions, or commands.
- It contains exactly one explicit `--profile PROFILE` or `--profile=PROFILE`
  selector before any `--` boundary. Its selector must resolve to the same immutable
  profile ID already chosen for this workflow. A flag in child-process arguments
  is not an account selector. Do not trust a matching display name alone.
- The command still respects the skill's boundary: find only inspects metadata;
  recovery or resolution needs the user's explicit branch choice and target.

If a selector is missing, duplicated, ambiguous, or mismatched, stop and report the
account-binding problem. Do not append or replace a profile selector, reconstruct
or shorten the command, remove revision guards, change the default, or rerun an
upload to obtain a different command. Preserve the original command privately for
diagnosis. Only a reviewed, correctly profile-bound command may proceed unchanged.

Some CLI versions emit conflict/recovery commands without a profile selector, even
when the original upload was pinned. Those outputs do not satisfy this contract;
stop for a supported CLI fix or owner review rather than guessing the account.
