# Kirak integration profiles

One folder per service that the Kirak `integrations` module can connect to: HubSpot, GitHub, Slack,
and more. Each folder holds the **profile** the runtime loads, plus the listing and setup guide shown
in the [Kirak integrations directory](https://kirak.io/integrations).

A profile is data only: where a service authorizes, where its API lives, how to learn who connected,
and its quirks. With a profile, a kirak.json entry needs little more than a client ID:

```json
"integrations": {
  "providers": {
    "hubspot": {
      "profile": "hubspot",
      "client_id": "your-client-id",
      "scope": ["crm.objects.contacts.read"]
    }
  }
}
```

No `type` is needed: the profile's `auth.type` sets it. The client secret goes in the environment as
`KIRAK_INTEGRATION_HUBSPOT_CLIENT_SECRET`, never in kirak.json. See the [integrations module docs](https://kirak.io/docs/modules/integrations/).

## Bundled and community profiles

- **Bundled** profiles ship inside Kirak (`kirak/integrations/profiles/`), copied from this
  repository at each release. Name them in kirak.json with `"profile": "<name>"`; there is nothing
  to download. Copying a bundled profile into your project is an error.
- **Community** profiles live only here. Copy `profiles/<name>/profile.json` into your project as
  `integrations/<name>.json`, then name it in kirak.json the same way.

## Layout

```
profiles/
  hubspot/
    profile.json   what the runtime loads (schema/profile.schema.json)
    meta.json      the directory listing: description, category, tags, maintainer, free_plan
                   (schema/meta.schema.json)
    setup.md       how to get credentials in the vendor's console
    logo.svg       optional; the directory uses the service's favicon otherwise
    images/        optional screenshots for setup.md
schema/
  profile.schema.json   a copy of Kirak's profile schema; Kirak's copy is the one that counts
  meta.schema.json      the listing fields
scripts/validate.py     the checks CI runs on every pull request
template/               a starting point for a new profile
```

## Free plan

`free_plan` in `meta.json` says whether a profile works on the Kirak Free plan, whose apps can only
call allow-listed hosts. A Kirak maintainer sets it when the profile is reviewed. When it is `true`,
the hosts in that profile's `profile.json` are added to the Free plan's outbound allowlist.

## Contributing

New profiles and fixes are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). To report a wrong or
outdated profile, open an issue. Security problems go to security@kirak.io, not a public issue: see
[SECURITY.md](SECURITY.md).

## Licence and trademarks

The profiles, documentation and scripts are licensed under the Apache License 2.0
([LICENSE.md](LICENSE.md)).

Product names and logos are trademarks of their respective owners. Their use does not imply
endorsement. Third-party logos are not covered by the Apache License. To ask for a name or logo to be
removed, email trademark@kirak.io. See [TRADEMARKS.md](TRADEMARKS.md).
