# Shared credentials

Several apps or people may use one credential, such as an Apple distribution certificate.
Keep one item for it and refer to that item, instead of a copy for each app.

- Look for the existing item by name first, without listing unrelated ones. If it is
  missing, tell the user exactly what is missing. Don't make a new key, certificate or
  profile to get around that.
- For a credential that several people need, suggest an organization's vault. Who can use it
  follows from who is in the vault. Move an item there only if the user asks.
- That a credential exists doesn't mean that it may be used for this app. Each use still
  needs its own request and approval.

## Apple signing

These are different things, with their own items or fields:

| Credential | Belongs to |
| --- | --- |
| Distribution certificate with its private key | The Apple team, shared by its apps |
| Provisioning profile | One app and one way of distribution |
| App Store Connect API key | Uploads and other API calls |

Names that say what it is for help later, for example "Apple: iOS distribution signing" or
"Apple: Example App provisioning profile". Keep an existing layout unless the user wants it
changed.

## Before you change a shared item

Changing, grouping or moving an item gives it a new revision, and moving gives it a new ID. A
request that names the old one stops working. So wait until no request for the item is open or
running, and use the new revision, and ID, afterwards.

Never put real item IDs, account IDs or values into a public file or example.
