# Contributing a profile

Thank you for helping Kirak connect to more services. This repository takes pull requests that add
a profile, fix one, or improve a setup guide.

By participating you agree to our [Code of Conduct](CODE_OF_CONDUCT.md). Security problems in a
profile go to security@kirak.io, not a public issue: see [SECURITY.md](SECURITY.md).

## Ways to contribute

- **Report a wrong or outdated profile**: open an issue with the "Profile issue" form.
- **Ask for a service**: open an issue with the "New profile request" form.
- **Add or fix a profile**: open a pull request (see below). For a fix, GitHub's web editor on the
  file is enough.

## Adding a profile

1. Copy `template/` to `profiles/<name>/`. `<name>` is lowercase (`a-z`, `0-9`, `_`, `-`) and is the
   name people write in kirak.json, so pick the service's plain name: `pipedrive`, not
   `pipedrive-crm-oauth`.
2. Fill in `profile.json` from the vendor's documentation. The fields are described in the
   [integrations module docs](https://kirak.io/docs/modules/integrations/) and in
   `schema/profile.schema.json`. Set `docs_url` to the page you checked the facts against.
3. Fill in `meta.json` (below).
4. Write `setup.md` (below).
5. Run the checks: `pip install jsonschema` then `python scripts/validate.py`.
6. Open a pull request. Say whether you tested a real connect with your own vendor account.

### profile.json rules that matter most

- Every host in `api.base_url`, `api.allowed_hosts` and the OAuth URLs must belong to the vendor.
  A token is sent to these hosts.
- A placeholder (`{settings.x}`, `{connect.x}`, `{connection.x}`) must be declared under its
  section with a `pattern` that keeps the value to the vendor's own host names.
- `verify` is one cheap read that proves a connection works, such as "get the current user".
- `notes` are plain-language quirks for people and AI agents: token lifetimes, rate limits,
  anything that surprised you.

### meta.json

```json
{
  "description": "One sentence: what a user connects and what an app can do with it.",
  "category": "crm",
  "tags": ["contacts", "deals"],
  "maintainer": {"type": "community", "github": "your-github-name"},
  "free_plan": false
}
```

| Field | What to put |
| --- | --- |
| `description` | 10 to 160 characters, shown on the directory card. |
| `category` | One of the categories below, for the product's main job. |
| `tags` | Up to 8 search terms, lowercase kebab-case (`email-marketing`). Do not repeat the category. |
| `maintainer.type` | `community` for you. `vendor` only if you work for the service and your team will answer issues. `official` is for Kirak. |
| `maintainer.github` | The GitHub user or organisation that answers issues about this profile. |
| `free_plan` | Leave it `false`. A Kirak maintainer decides it at review (see "Free plan" below). |
| `logo_domain` | Optional. Only if the profile's `website` would give the wrong icon, such as a shared parent domain. |
| `logo_source` | Only with a `logo.svg`: the vendor's brand page or press kit you took it from. |

Categories:

| Category | For |
| --- | --- |
| `crm` | CRM, sales engagement, call recording |
| `finance` | Accounting, invoicing, expenses, banking |
| `commerce` | Stores, marketplaces, carts |
| `marketing` | Email marketing, ads, forms, SEO |
| `communication` | Chat, meetings, SMS, phone |
| `workspace` | Office suites that span mail, calendar, files and docs |
| `project-management` | Issue trackers, tasks, roadmaps |
| `knowledge` | Wikis, notes, knowledge bases |
| `files` | File storage and sharing, e-signature |
| `data` | No-code databases, spreadsheets, BI data sources |
| `developer-tools` | Code hosting, CI, hosting, error tracking |
| `support` | Help desks, live chat, ticketing |
| `hr` | HRIS, payroll, applicant tracking |
| `analytics` | Product and web analytics |
| `content` | CMS, design, video |
| `social` | Social networks and publishing |
| `ai` | Model APIs a user brings their own key for |
| `other` | Anything that fits nowhere above |

Payments, notifications, file storage for the app itself, vector stores and AI models are Kirak
modules. A profile is for a service each *user* connects with their own account.

### setup.md

Step-by-step instructions for getting credentials in the vendor's console. Start with frontmatter
that links the vendor's own guide:

```markdown
---
provider_docs: https://developers.example.com/oauth
---

1. Open the developer console and create an app.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add these scopes: {{scopes}}
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the secret in the
   environment as `{{env.client_secret}}`.
```

Never write key names, URLs or scopes by hand: use these placeholders, which kirak.io fills in from
the profile. The checks fail on an unknown one.

| Placeholder | Becomes |
| --- | --- |
| `{{redirect_uri}}` | `https://<your-app>/integrations/<name>/callback` |
| `{{instance}}` | The integration's name in kirak.json |
| `{{kirak_json.client_id}}` | Where the client ID goes in kirak.json (oauth2) |
| `{{kirak_json.settings.<key>}}` | Where a profile setting goes in kirak.json |
| `{{env.client_secret}}` | The client secret's environment variable (oauth2) |
| `{{env.api_key}}` | The API key's environment variable (api_key) |
| `{{env.webhook_secret}}` | The webhook secret's environment variable, when the profile signs webhooks with one |
| `{{scopes}}` | The profile's default scopes, with what each one means |

Plain Markdown only: no HTML, no MDX. Screenshots go in `images/` (PNG, JPEG, WebP or SVG, up to
300 KB each) and are linked as `![What it shows](images/step-2.png)`. Do not put secrets, real
client IDs or personal data in a screenshot.

### Logos

You do not need to add a logo. The directory uses the service's own website icon, fetched when
kirak.io is built. Add a `logo.svg` only if that icon is wrong and the vendor publishes an official
SVG: take it unmodified from their brand page, set `logo_source`, and keep it under 32 KB with no
scripts, embedded images or external links. Logos are trademarks of their owners and are not
covered by this repository's licence: see [TRADEMARKS.md](TRADEMARKS.md).

## Free plan

Apps on the Kirak Free plan can only call allow-listed hosts. `free_plan: true` puts the hosts in
the profile's `profile.json` on that list. A Kirak maintainer sets the field at review, editing your
pull request if needed; the checks post the hosts it would allow on every pull request that changes
it. A profile whose API host is known only when a user connects (a per-customer subdomain) cannot
be on the Free plan until Kirak adds a rule for that vendor.

## Review

Kirak maintainers review every pull request and may edit it before merging, including `free_plan`,
`maintainer` and the description. Merged profiles appear on kirak.io at the next site build. A
community profile is not bundled into Kirak unless Kirak decides to, at a release.

## Sign off your commits (Developer Certificate of Origin)

This repository uses the **Developer Certificate of Origin (DCO)**, the same as the Kirak runtime:
a statement that you have the right to submit your contribution. It is **not** a copyright
assignment; you keep the copyright, and your contribution is licensed under the Apache License 2.0.

Add a `Signed-off-by` line to each commit with `git commit -s`. The name and email must match your
commit author and be a real identity. By signing off you certify the statement in the [DCO](DCO)
file. Edits made in GitHub's web editor need the sign-off line added to the commit message.

## License of contributions

By contributing, you agree that your contributions are licensed under the **Apache License 2.0**
(see [LICENSE.md](LICENSE.md)). This does not apply to third-party logos, which you may only add as
described under "Logos".
