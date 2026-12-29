<p align="center">
  <a href="https://kirak.io">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset=".github/assets/kirak-wordmark-white.svg">
      <img alt="Kirak" src=".github/assets/kirak-wordmark-black.svg" width="280">
    </picture>
  </a>
</p>

# Kirak Integration Profiles Catalog

Declarative, zero-code integration profiles powering the **Kirak Integrations Module**.

This repository serves as the official public registry for third-party service profiles. Each profile encapsulates everything the Kirak runtime needs to connect, authenticate, proxy, page, rate-limit, and verify webhooks for a specific SaaS provider — without writing a single line of vendor-specific SDK code.

Profiles in this catalog power the [Kirak Integrations Directory](https://kirak.io/integrations).

---

## What is an Integration Profile?

In Kirak, an integration profile is a strict, declarative JSON manifest (`profile.json`) specifying a vendor's:
- **OAuth 2.0 / API Key Handshake:** Authorize URLs, token exchange, PKCE rules, client authentication, and refresh rotation.
- **Identity & Multi-Tenancy:** User identity extraction (`/me` endpoints) and multi-workspace / organization routing (`sites`).
- **Dynamic Routing & SSRF Boundaries:** Base URLs, region endpoints, allowed vendor hosts, and anchored regex patterns.
- **Traffic Governance:** Automatic pagination parsing (`cursor`, `offset`, `page`, `link_header`) and rate-limit backoff.
- **Webhook Ingestion:** Cryptographic signature verification (HMAC SHA-256, Ed25519, tokens), timestamp tolerance, and handshake challenges.

Once a profile is defined, an application configures the integration in `kirak.json` with minimal markup:

```json
{
  "modules": ["integrations"],
  "integrations": {
    "providers": {
      "hubspot": {
        "profile": "hubspot",
        "client_id": "your-client-id",
        "scope": ["crm.objects.contacts.read"]
      }
    }
  }
}
```

Authentication secrets stay strictly out of `kirak.json`, populated via environment variables (e.g. `KIRAK_INTEGRATION_HUBSPOT_CLIENT_SECRET=...`).

---

## Bundled vs. Community Profiles

### 1. Bundled Profiles (15 Providers in Kirak Core)
Kirak bundles 15 pre-validated profiles directly inside the `kirak` runtime:
- **Available out of the box:** `github`, `google`, `slack`, `hubspot`, `shopify`, `jira`, `confluence`, `dropbox`, `stripe`, `zoom`, `salesforce`, `zendesk`, `intercom`, `mailchimp`, `xero`.
- **Usage:** Simply specify `"profile": "<name>"` in `kirak.json`. No download required.

### 2. Community Catalog (50+ Profiles & Rapidly Growing)
This repository hosts the extended catalog of community-contributed and actively maintained integration profiles.
- **Usage:**
  1. Locate the profile in `profiles/<name>/`.
  2. Copy `profile.json` into your project root at `integrations/<name>.json`.
  3. Reference the profile name in `kirak.json`:
     ```json
     "integrations": {
       "providers": {
         "linear": {
           "profile": "linear",
           "client_id": "your-linear-client-id"
         }
       }
     }
     ```
  4. Provide your secret in `.env`:
     ```ini
     KIRAK_INTEGRATION_LINEAR_CLIENT_SECRET=your-linear-client-secret
     ```

---

## Repository Structure

```text
kirak-integration-profiles/
├── profiles/                  # Individual provider bundles
│   ├── hubspot/
│   │   ├── profile.json       # Technical contract loaded by Kirak runtime
│   │   ├── meta.json          # Catalog listing: title, description, category, tags
│   │   ├── setup.md           # Developer console walkthrough with template variables
│   │   ├── logo.svg           # Optional: Sanitized brand icon (< 32 KB)
│   │   └── images/            # Optional: Console walkthrough screenshots (< 300 KB)
│   ├── linear/
│   ├── shopify/
│   └── ...                    # 50+ providers
├── schema/
│   ├── profile.schema.json    # JSON Schema definition for profile.json
│   └── meta.schema.json       # JSON Schema definition for meta.json
├── scripts/
│   └── validate.py            # Strict validation suite executed on every pull request
├── template/                  # Starter template for drafting a new profile bundle
├── AGENTS.md                  # Comprehensive authoring guide for AI coding agents
├── CONTRIBUTING.md            # Contribution rules and guidelines for human developers
├── SECURITY.md                # Vulnerability disclosure policy and reporting process
└── TRADEMARKS.md              # Brand usage and takedown policy
```

---

## Testing & Validation

All profiles in this repository are strictly validated before merge:

```bash
# Install schema validation dependencies
pip install "jsonschema>=4.18"

# Run repository validation checks
python scripts/validate.py
```

If you have a local checkout of the Kirak runtime (`kirak`), include it in `PYTHONPATH` to run Kirak's comprehensive runtime placeholder, SSRF host security, and connect-lifecycle checks:

```bash
PYTHONPATH=/path/to/kirak python scripts/validate.py
```

---

## Contributing

We welcome community contributions, provider additions, and bug fixes!

- **For Human Developers:** Read [CONTRIBUTING.md](CONTRIBUTING.md) for step-by-step instructions, schema rules, metadata categories, and Developer Certificate of Origin (DCO) sign-off requirements.
- **For AI Coding Agents:** Consult [AGENTS.md](AGENTS.md) for a rigorous, step-by-step operational specification, sequence diagrams, security pattern guidelines, and Python offline verification harnesses.

To report an outdated profile or request a new integration, please [open an issue](https://github.com/kirak-io/kirak-integration-profiles/issues).

---

## Security

Security vulnerabilities (such as SSRF risks, host pattern bypasses, or webhook verification flaws) should be reported privately to **security@kirak.io**. Please **do not** open public issues for suspected vulnerabilities. Read our full [Security Policy](SECURITY.md) for our commitments and coordinated disclosure process.

---

## License & Trademarks

- **Code & Documentation:** Licensed under the [Apache License 2.0](LICENSE.md).
- **Trademarks & Brand Assets:** Product names, company logos, and trademarks shown in this repository and on `kirak.io` belong exclusively to their respective owners. They are used nominatively to identify integration targets and compatibility. Third-party brand assets are not covered by the Apache License 2.0. See [TRADEMARKS.md](TRADEMARKS.md) for our brand policy and takedown procedures.
