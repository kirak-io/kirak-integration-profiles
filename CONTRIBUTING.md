# Contributing to Kirak Integration Profiles

Thank you for helping expand the Kirak integration ecosystem! This repository welcomes community contributions: adding new service profiles, updating existing integrations, and improving setup guides.

By participating, you agree to abide by our [Code of Conduct](CODE_OF_CONDUCT.md). Suspected security vulnerabilities must be reported privately to **security@kirak.io** rather than via public issues: see [SECURITY.md](SECURITY.md).

---

## What Belongs Here?

Before starting work, ensure the target service belongs in the **Integrations Module**:

- **Integration Profiles (This Repository):** Third-party SaaS platforms and APIs where *each application user or tenant connects with their own account* (e.g., GitHub, Linear, Slack, HubSpot, Jira, Shopify, QuickBooks, Discord).
- **Kirak Core Modules (`kirak-core`):** Application-level infrastructure services (Payments, Notifications, Cloud Storage, Vector Databases, AI Models, and Background Schedulers) are built into the core framework. Do not build integration profiles for them.

---

## Ways to Contribute

1. **Add a New Profile:** Build a profile bundle for a service not yet in Kirak.
2. **Update an Existing Profile:** Update endpoints, add newly published scopes, adjust pagination/rate-limit headers, or update API versions.
3. **Improve Setup Guides:** Enhance `setup.md` instructions with clear console steps and screenshots.
4. **Report Outdated Profiles:** [Open an issue](https://github.com/kirak-io/kirak-integrations-profile/issues) if a vendor has deprecated an endpoint or changed their OAuth flow.

---

## Step-by-Step Contribution Guide

### 1. Check for Existing Profiles
- Search the `profiles/` directory in this repository.
- Run `kirak catalog --json` to verify the provider is not already bundled inside Kirak Core.
- If the service already exists, improve the existing profile rather than creating a duplicate.

### 2. Scaffold from the Template
Choose a clean, lowercase name matching the provider's standard brand (`a-z`, `0-9`, `_`, `-`), such as `linear` or `hubspot` (not `linear-api-oauth`). Copy the template folder:

```bash
cp -r template/ profiles/<name>/
```

### 3. Author `profile.json`
`profile.json` is the technical contract executed by the Kirak runtime. Every fact must come directly from official vendor documentation.

> [!TIP]
> If you are using an AI coding agent or want a deep architectural walkthrough of how Kirak parses every section (OAuth2, PKCE, Private Key JWT, dynamic SSRF regexes, multi-tenant `sites`, rate limits, pagination, and webhooks), consult **[AGENTS.md](AGENTS.md)**.

#### Core Rules that Matter Most:
- **Vendor Host Boundaries:** Every host in `api.base_url`, `api.allowed_hosts`, and OAuth URLs must belong strictly to the vendor. A user's bearer token is sent to these endpoints.
- **Strict Regex Patterns:** Every placeholder (`{settings.x}`, `{connect.x}`, `{connection.x}`) must have a strict regex pattern (e.g. `^[a-zA-Z0-9-]{1,63}$`) to prevent SSRF and token leakage.
- **Connect vs. Connection:** Parameters passed during connect (`{connect.x}`) are ephemeral and disappear after the code exchange. Any value needed later (`refresh_url`, `api.base_url`) must be stored in `connection` using `"from": "connect"`.
- **Declared Secrets:** `secrets` lists exactly the secrets the profile uses, under Kirak's names (`client_secret`, `private_key`, `webhook_secret`, `api_key`), each with the vendor's own `label` for it and a `where` click path to find it. Never a value. See Step 4 of [AGENTS.md](AGENTS.md).
- **Minimal Default Scopes:** `scopes.default` must contain only the minimal permissions necessary for basic read operations and `verify`.
- **Honest Testing Status:** The last line of `notes` must state the verification status:
  `"Written from the vendor docs on YYYY-MM-DD; not yet checked against a live account."`

---

### 4. Author `meta.json`
`meta.json` configures the listing on [kirak.io/integrations](https://kirak.io/integrations):

```json
{
  "description": "Connect to Linear to manage issues, track team roadmaps, and sync sprints.",
  "category": "project-management",
  "tags": ["issues", "roadmaps", "sprints"],
  "maintainer": {
    "type": "community",
    "github": "your-github-username"
  }
}
```

| Field | Description & Rules |
|---|---|
| `description` | 10 to 160 characters describing what a user connects and what an application can do. |
| `category` | Must match one of the 18 approved categories in the table below. |
| `tags` | Up to 8 lowercase kebab-case search terms (`email-marketing`). Do not repeat the category name. |
| `maintainer.type` | Set to `"community"`. (`"vendor"` is reserved for official vendor teams; `"official"` is for Kirak maintainers). |
| `maintainer.github` | GitHub username or organization responsible for reviewing community issues for this profile. |
| `logo_domain` | *(Optional)* If the profile's `website` would yield the wrong favicon (e.g. shared parent domain). |
| `logo_source` | *(Mandatory if `logo.svg` is present)* URL to vendor's official press kit or brand page. |

#### Approved Categories:

| Category | Typical Integration Targets |
|---|---|
| `crm` | CRM systems, sales engagement, call logging, leads |
| `finance` | Accounting, invoicing, corporate expenses, banking |
| `commerce` | Online stores, marketplaces, shopping carts, orders |
| `marketing` | Email marketing, campaigns, ads, lead generation, SEO |
| `communication` | Team chat, messaging, video meetings, SMS, telephony |
| `workspace` | Productivity suites spanning email, calendars, docs |
| `project-management` | Issue trackers, task boards, sprint planning, roadmaps |
| `knowledge` | Team wikis, note-taking apps, documentation bases |
| `files` | Cloud file management, asset sharing, e-signatures |
| `data` | Spreadsheets, no-code databases, BI analytics |
| `developer-tools` | Source code repositories, CI/CD, error tracking |
| `support` | Customer ticketing, live chat, help desks |
| `hr` | HRIS, payroll, applicant tracking, recruitment |
| `analytics` | Web analytics, product metrics, behavioral data |
| `content` | Headless CMS, creative design tools, video platforms |
| `social` | Social networks, content scheduling, publishing |
| `ai` | External AI APIs where users supply their own keys |
| `other` | Specialized services fitting none of the above |

---

### 5. Author `setup.md`
`setup.md` is a human-readable walkthrough explaining how developers configure credentials in the vendor's developer console.

#### Rules for `setup.md`:
1. **Mandatory Frontmatter:** Must begin with `provider_docs: https://...` pointing to the vendor's official setup guide.
2. **Zero Raw HTML:** HTML tags (`<details>`, `<summary>`, `<br>`, `<img>`) are strictly prohibited and rejected by validation.
3. **Whitelisted Placeholders Only:** Never write hardcoded URLs or dummy keys. Use these dynamic placeholders:

| Placeholder | Rendered Output on kirak.io |
|---|---|
| `{{redirect_uri}}` | `https://<your-app>/integrations/<name>/callback` |
| `{{instance}}` | The integration instance name configured in `kirak.json` |
| `{{kirak_json.client_id}}` | Where the client ID goes in `kirak.json` (OAuth2) |
| `{{env.client_secret}}` | Name of the environment variable for client secret |
| `{{env.api_key}}` | Name of the environment variable for API key |
| `{{env.webhook_secret}}` | Name of the environment variable for webhook signing secret |
| `{{env.private_key}}` | Name of the environment variable for private key JWT |
| `{{scopes}}` | Rendered list of default scopes and their descriptions |
| `{{kirak_json.settings.<key>}}` | Setting key configured under the instance in `kirak.json` |

#### Screenshots:
Screenshots are optional and must be placed in `profiles/<name>/images/` (PNG, JPEG, WebP, or SVG, under 300 KB each). Reference them with standard markdown: `![Console Setup](images/step-1.png)`. Never capture real client secrets or personal data.

---

### 6. Logos (`logo.svg`, Optional)
By default, the directory automatically fetches the service's favicon from `website`.
If the favicon is unrepresentative and the vendor publishes an official SVG:
- Place it at `profiles/<name>/logo.svg`.
- Must be smaller than **32 KB**.
- Must contain a valid `<svg>` root element with `viewBox`.
- Strictly forbidden: `<script>`, `<image>`, `data:image/` inline base64, `<foreignObject>`, `href="http..."`, or `onload=` handlers.
- Document `logo_source` in `meta.json`.

---

## Testing & Validation

Before opening a pull request, run the repository validation suite:

```bash
# Install schema dependencies
pip install "jsonschema>=4.18"

# Validate all profile folders
python scripts/validate.py
```

Validation verifies:
- JSON syntax and compliance with `schema/profile.schema.json` and `schema/meta.schema.json`.
- Required files are present (`profile.json`, `meta.json`, `setup.md`).
- All `setup.md` placeholders belong to the allowed whitelist.
- No raw HTML exists outside code fences.
- SVG logo sanitization constraints are satisfied.

If you have a local checkout of the Kirak runtime (`kirak-core`), run with `PYTHONPATH` to execute runtime-level checks:

```bash
PYTHONPATH=/path/to/kirak-core python scripts/validate.py
```

---

## Submitting Your Pull Request

### 1. Developer Certificate of Origin (DCO) Sign-off
Kirak requires a Developer Certificate of Origin (DCO) sign-off on every commit. This certifies that you authored or have the legal right to submit the contribution under the Apache License 2.0.

Sign off your commit using the `-s` flag:

```bash
git commit -s -m "feat(profiles): add Linear integration profile"
```

This appends a sign-off line:
```text
Signed-off-by: Jane Developer <jane@example.com>
```

### 2. Pull Request Description
In your pull request:
- Link the vendor's API documentation pages used to build the profile.
- Confirm whether `python scripts/validate.py` passed cleanly.
- State whether you tested the profile against a live vendor account.
- Note any vendor quirks or schema gaps encountered.
