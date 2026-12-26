# Shared signing credentials and operational inventory

A shared credential is an existing credential with an explicitly authorized use,
not a grant to every app, Team member, or agent. Before a release or operation,
identify the specific missing dependency, its owner, intended service/app,
environment and scope. Look for that named item in the selected authorized
profile using supported value-free metadata. Do not enumerate unrelated vault
contents or inspect protected values merely to tidy the inventory.

For Apple signing, distinguish the team-level distribution certificate and its
private key from provisioning profiles scoped to a specific app, bundle ID,
team, distribution method, entitlements and validity window. If several apps
already use the same authorized certificate, keep one canonical credential
reference. Keep app-specific provisioning profiles separately identified; they
are not interchangeable merely because their certificate is shared. Existing
App Store Connect API credentials are a separate authority and purpose.

Use concise purpose-based titles, for example:

- Apple — Shared iOS Distribution Signing
- Apple — Example App Provisioning Profile
- Apple — App Store Connect Release API

These are examples, not instructions to create items or move existing fields.
Add team or environment qualifiers when needed to distinguish actual custody.
An existing combined item may already hold both the shared certificate and
explicitly identified app profiles; retain that layout unless its owner
authorizes a separate migration. Reuse its exact existing item and field or
attachment references. Never duplicate or generate a new private key,
certificate, API credential or provisioning profile merely for organization
or to work around an unavailable approval. If a required credential is absent,
report the exact dependency and use the owner's authorized protected entry or
existing issuer workflow; do not guess or fabricate it.

Before organizing an item, coordinate with active signing, publish and other
approval-bound operations that use it. Do not rename, regroup, rotate, replace
or move an item while any dependent request is pending, approved or executing.
Wait for the operation and credential-consuming child to finish; confirm the
owner-authorized metadata edit preserves the same item, field and attachment
identities and policies, without exposing values. Afterward, resolve the new
current revision through supported value-free metadata before a future request.
Do not reuse a stale approval or claim a metadata comparison proves unchanged
encrypted values.

For approved injection, bind the exact current profile, item ID, field or
attachment ID and revision to the narrowly authorized process, as described
in [Request](../../request/SKILL.md). Keep certificate/private-key material and
other protected inputs out of chat, logs and repository source. Never record
real item IDs, account IDs, certificate keys, profile bytes, or current approval
references in a public skill or example. An inventory entry or canonical title
does not replace trusted-device approval or grant a new credential's use.
