# Writing and Testing Integration Profiles: A Guide for AI Agents

This guide provides definitive, actionable instructions for an AI agent tasked with creating, fixing, or testing an integration profile in this repository. It details how to turn a vendor's API and OAuth reference into a production-ready profile bundle (`profiles/<name>/profile.json`, `meta.json`, and `setup.md`).

Two sources describe the format; when they disagree, **Kirak's schema is the authoritative source of truth**:
1. `schema/profile.schema.json`: Every field has a strict `description` and JSON schema definition.
2. The [Kirak Integrations Module Documentation](https://kirak.io/docs/modules/integrations/) and the Integration Profile Reference.

---

## 1. Ground Rules & Principles

Every agent operating in this repository must strictly adhere to these seven rules:

1. **Every fact comes directly from official vendor documentation.** URLs, scopes, header names, signing recipes, error payloads, and pagination mechanisms must never be guessed, recalled from memory, or copied from another vendor because "it looks similar". If a fact cannot be confirmed in the vendor's docs, omit the optional field and document the omission in `notes`.
2. **Cite sources and record facts.** Set `docs_url` in `profile.json` to the primary developer documentation page. In `setup.md`, set `provider_docs` in the frontmatter to the vendor's app creation / developer console guide. Maintain a research fact sheet while inspecting docs (see Section 5, Step 2). Set `api_spec` to the vendor's machine-readable API description (an OpenAPI or Swagger file, a Google Discovery document, a GraphQL endpoint that answers introspection with no key, a GraphQL schema file in SDL with `"format": "graphql_sdl"`, or, for a docs site whose reference pages each embed an OpenAPI document, its llms.txt index with `"format": "openapi_pages"`), with `"source": "vendor"`, and every file when the vendor splits it. Fetch each URL and check it is such a file before listing it. Only when the vendor publishes none, list a third-party description (for example the provider's files on apis.io) with `"source": "third_party"`; never use one where the vendor's exists. When the profile has `webhooks` and that description does not cover them, list the events in `webhooks.events`, each body taken from the vendor's own example or field table, with the page's URL and the date in `source`; leave `schema` out when the docs do not show the body, and set `events_complete` only when every event the docs name is listed.
3. **Never bend the schema.** When a provider implements an API behavior that the schema cannot express, do not overload or misuse an existing field. Omit that specific capability (e.g., skip `webhooks` or `revoke`), document the exact vendor behavior in `notes`, and report the gap.
4. **Host and Token Security Boundaries.** A user's bearer token or API key is sent to every host declared in `api.base_url`, `api.allowed_hosts`, and OAuth URLs. You must list only hosts owned by the vendor. Every URL placeholder must have a strict regex `pattern` (e.g., `^[a-zA-Z0-9-]{1,63}$`) to prevent Server-Side Request Forgery (SSRF) and credential exfiltration.
5. **No Secret Values Anywhere.** Never include real client secrets, API keys, bearer tokens, or personal identifiers in any profile, test script, setup guide, or pull request. The `secrets` section only names the secrets the service needs and says where to get them (Step 4); the values live in environment variables.
6. **Honest Testing Status.** The last entry in `notes` must state the exact verification status:
   `"Written from the vendor docs on YYYY-MM-DD; not yet checked against a live account."`
   Only change this to `"Checked against a live account on YYYY-MM-DD."` if an end-to-end live check was executed with a real vendor account.
7. **Strict Markdown & Plain ASCII.** All files must use plain ASCII characters: straight quotes (`"` and `'`), standard hyphens (`-`), and literal three dots (`...`). In `setup.md`, raw HTML tags are strictly prohibited by repository validation.

---

## 2. Kirak Integration Architecture & Mental Model

To build an accurate profile, you must understand how the Kirak Integrations Runtime interprets each field at runtime:

```mermaid
sequenceDiagram
    autonumber
    actor User as Client App / User
    participant K as Kirak Runtime
    participant DB as Kirak Database
    participant V as Vendor API

    Note over User,V: Phase 1: Connection & OAuth Consent
    User->>K: POST /integrations/{name}/connect {settings/connect params}
    K->>K: Validate connect params against profile regex patterns
    K->>User: Returns {connect_url, state} (built from auth.authorize_url + PKCE)
    User->>V: Opens connect_url in browser, authorizes scopes
    V->>K: Redirects to GET /integrations/{name}/callback?code=...&state=...
    K->>V: POST auth.token_url (code exchange using auth.token_auth)
    V-->>K: Returns {access_token, refresh_token, expires_in}
    K->>V: Executes account lookup (account.from / account.url)
    K->>DB: Encrypts & stores connection, tokens, account ID, and sites

    Note over User,V: Phase 2: Proxied API Requests & Auto-Refresh
    User->>K: GET/POST /integrations/{name}/proxy?path=/endpoint
    alt Access Token Expired
        K->>V: POST auth.refresh_url (refreshes token, checks refresh_rotates)
        V-->>K: Returns new token pair
        K->>DB: Updates stored credentials
    end
    K->>V: Forwards call to api.base_url + path with auth.key injected
    V-->>K: Returns response (checked for api.errors and rate_limit headers)
    K-->>User: Returns vendor response payload

    Note over User,V: Phase 3: Webhook Verification & Ingestion
    V->>K: POST /integrations/{name}/webhooks
    K->>K: Handles webhooks.handshake (if challenge/CRC required)
    K->>K: Verifies webhooks.signature (HMAC / Public Key / Token)
    K->>K: Extracts webhooks.event and deduplicates via delivery_id
    K->>User: Dispatches verified payload to registered application hooks
```

---

## 3. Directory Layout & The 3-File Bundle

Each integration profile resides in its own folder under `profiles/<name>/`:

```text
profiles/<name>/
├── profile.json       # Required: Complete technical declaration
├── meta.json          # Required: Catalog card metadata, category, and tags
├── setup.md           # Required: Console walkthrough for human developers
├── logo.svg           # Optional: Clean SVG brand icon (< 32 KB, no scripts)
└── images/            # Optional: Screenshots referenced in setup.md (< 300 KB each)
```

- `<name>` must be lowercase alphanumeric with hyphens or underscores (`^[a-z][a-z0-9_-]{0,63}$`), matching the vendor's primary brand identifier (e.g., `linear`, `shopify`, `postmark`, not `linear-oauth2-api`).
- The directory name, the `name` field in `profile.json`, and the profile key in `kirak.json` must be identical.

---

## 4. Master Annotated Profile Skeleton (`profile.json`)

Use this comprehensive reference skeleton to understand all possible sections and their nesting:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "profile_version": 1,
  "name": "service_name",
  "title": "Service Display Name",
  "website": "https://www.example.com",
  "docs_url": "https://developers.example.com/docs/api",

  "auth": {
    "type": "oauth2",
    "authorize_url": "https://app.example.com/oauth/authorize",
    "token_url": "https://api.example.com/oauth/token",
    "refresh_url": "https://api.example.com/oauth/token",
    "revoke_url": "https://api.example.com/oauth/revoke",
    "revoke": {
      "method": "POST",
      "client_auth": "basic",
      "format": "form",
      "token_param": "token",
      "token": "refresh"
    },
    "pkce": true,
    "token_auth": "basic",
    "token_format": "form",
    "scope_separator": " ",
    "scope_param": "scope",
    "refresh_rotates": true,
    "token_path": "access_token",
    "refresh_token_path": "refresh_token",
    "expires_in_path": "expires_in",
    "scope_path": "scope",
    "key": {
      "in": "header",
      "name": "Authorization",
      "prefix": "Bearer "
    }
  },

  "secrets": {
    "client_secret": {"label": "Client secret", "where": "Example developer console > your app > Credentials > Client secret"},
    "webhook_secret": {"label": "Signing secret", "where": "Example developer console > your app > Webhooks > Signing secret"}
  },

  "scopes": {
    "default": ["read:profile"],
    "offline": "offline_access",
    "known": {
      "read:profile": "Read user account details",
      "write:data": "Create and modify resources"
    },
    "satisfied_by": {
      "read:profile": ["write:data"]
    }
  },

  "settings": {
    "subdomain": {
      "description": "Tenant subdomain configured in kirak.json",
      "pattern": "^[a-z0-9-]{1,63}$"
    }
  },

  "connect": {
    "workspace": {
      "description": "Workspace passed dynamically during connect",
      "pattern": "^[a-z0-9-]{1,63}$"
    }
  },

  "connection": {
    "workspace": {
      "from": "connect",
      "key": "workspace",
      "pattern": "^[a-z0-9-]{1,63}$"
    }
  },

  "account": {
    "from": "request",
    "url": "https://api.example.com/v1/me",
    "id": "id",
    "label": "{first_name} {last_name}"
  },

  "api": {
    "base_url": "https://api.example.com/v1",
    "allowed_hosts": ["uploads.example.com"],
    "default_headers": {
      "Accept": "application/json",
      "X-API-Version": "2026-01-01"
    },
    "errors": {
      "code_path": "error.code",
      "success_path": "success",
      "token_invalid": ["invalid_token", "token_expired"],
      "scope_missing": ["insufficient_scope"]
    },
    "timeout": 30
  },

  "pagination": {
    "style": "cursor",
    "param": "starting_after",
    "next": "next_cursor",
    "size_param": "limit",
    "max_size": 100,
    "items_path": "data",
    "more": "has_more"
  },

  "rate_limit": {
    "status": [429],
    "retry_after": "Retry-After",
    "remaining": "X-RateLimit-Remaining",
    "limit": "X-RateLimit-Limit",
    "reset": "X-RateLimit-Reset",
    "scope": "connection"
  },

  "webhooks": {
    "secret": "webhook_secret",
    "signature": {
      "header": "X-Example-Signature-256",
      "algorithm": "hmac-sha256",
      "encoding": "hex",
      "prefix": "sha256=",
      "signed": "{timestamp}.{body}",
      "parts": {
        "signature": "v1",
        "timestamp": "t"
      },
      "timestamp": {
        "tolerance": 300,
        "unit": "s"
      }
    },
    "event": {
      "path": "event_type",
      "action_path": "action"
    },
    "delivery_id": {
      "header": "X-Delivery-ID"
    },
    "account_path": "account.id"
  },

  "verify": {
    "method": "GET",
    "path": "/me"
  },

  "notes": [
    "Tokens expire in 3600 seconds; refresh token rotates on each exchange.",
    "Rate limits are enforced per connected user (100 req/min).",
    "Written from the vendor docs on 2026-11-05; not yet checked against a live account."
  ],

  "examples": [
    {
      "title": "Get current user profile",
      "method": "GET",
      "path": "/me"
    }
  ]
}
```

---

## 5. Step-by-Step Profile Authoring Workflow

Follow this ten-step operating procedure for every profile:

### Step 1: Scoping & Discovery
1. **Check existing profiles:** Search `profiles/` in this repository and run `kirak catalog --json` to verify the provider is not already bundled.
2. **Verify it belongs in Integrations:**
   - **Kirak Core Modules:** Payments (Stripe, Razorpay), Notifications (SES, Twilio), Cloud Storage (S3, GCS), AI models, Vector databases, and Background Schedulers are built into Kirak Core. **Do not create integration profiles for them.**
   - **Integration Profiles:** Built for third-party platforms that each *tenant or end-user connects with their own account* (e.g., GitHub, Shopify, HubSpot, Salesforce, Linear, Slack, QuickBooks, Discord).
3. **Copy the starter template:**
   Copy `template/` to `profiles/<name>/`.

---

### Step 2: Research & Build the Fact Sheet
Read the vendor's official documentation before writing JSON. Locate these specific resources:

| Topic | Vendor Documentation Section | Key Data to Extract |
|---|---|---|
| **Authentication** | OAuth 2.0 Guide / API Security | `authorize_url`, `token_url`, client auth method, PKCE support |
| **Tokens & Lifecycle** | Token Management / Refreshing | Token expiry times, `refresh_url`, rotation policy, revocation endpoint |
| **Scopes** | Scopes & Permissions Reference | Minimal default scopes, offline scope, full scope dictionary |
| **API Architecture** | API Reference / Getting Started | `base_url`, multi-region hosts, custom headers (versioning) |
| **Current User** | Users / Organizations (`/me`) | Endpoint URL, account ID path, display label template |
| **Pagination** | Paging / List Collections | Style (`cursor`, `offset`, `page`, `link_header`), item list path |
| **Rate Limiting** | Rate Limits & Throttling | Status codes (`429`, `403`), headers (`Retry-After`, `X-RateLimit-*`) |
| **Webhooks** | Webhook Security / Signatures | Header name, HMAC algorithm, signed template, timestamp tolerance |

Create a private research fact sheet in your workspace notes with URLs and citations:

```text
token_url      https://api.vendor.com/oauth/token        docs.vendor.com/oauth#exchange  "POST client_id/secret in body"
token_auth     body                                      docs.vendor.com/oauth#exchange  "Pass credentials in request body"
refresh        rotates                                   docs.vendor.com/oauth#refresh   "Invalidates previous refresh token"
webhook sig    X-Vendor-Signature, hmac-sha256 of t.body docs.vendor.com/webhooks#verify "Format: t=...,v1=..."
```

---

### Step 3: Configure Authentication (`auth`)

#### OAuth 2.0 (`auth.type: "oauth2"`)
Set `authorize_url` and `token_url`. Configure only what deviates from standard defaults (`token_auth: "basic"`, `pkce: true`, `token_format: "form"`, `scope_separator: " "`):

| Vendor Behavior | Configuration |
|---|---|
| Client ID & secret passed in POST body | `"token_auth": "body"` |
| Client proves identity with private key JWT | `"token_auth": "private_key_jwt"` and `auth.jwt` (see below) |
| Public client: no secret, PKCE only | `"token_auth": "none"` (keep `pkce` on; declare no `client_secret`) |
| Token request payload must be JSON | `"token_format": "json"` |
| Vendor rejects PKCE | `"pkce": false` |
| Scopes delimited by commas | `"scope_separator": ","` |
| Scopes configured in vendor app dashboard | `"scope_param": false` |
| Vendor sends the code back as a form POST (`response_mode=form_post`) | `"authorize_params": { "response_mode": "form_post" }` (the callback takes GET and POST) |
| Separate token refresh endpoint | `"refresh_url": "https://..."` |
| Every refresh invalidates previous refresh token | `"refresh_rotates": true` |
| Explicit scope needed for refresh token | `"scopes": { "offline": "offline_access" }` |
| Non-standard token response path | `"token_path": "authed_user.access_token"` |
| Token expiry sent as ISO timestamp or epoch | `"expires_at_path": "expires_at"` |
| Custom token header (not `Authorization: Bearer`) | `"key": { "in": "header", "name": "X-Custom-Token" }` |
| App-level access without user login | `"grants": ["authorization_code", "client_credentials"]` |
| Vendor names the client id differently (`client_key`) | `"client_id_param": "client_key"` (authorize URL and token request bodies) |
| Extra field on the code exchange only | `"token_params": { "expiring": "1" }` |
| Extra field on the client credentials request only | `"client_credentials_params": { "username": "{settings.username}" }` (settings only) |
| Scope names the instance's own host | `"scopes": { "default": ["https://{settings.environment_host}/user_impersonation"] }` (settings only) |
| Vendor takes a registered name as `redirect_uri` (eBay's RuName) | `"redirect_uri": "{settings.runame}"` (settings only; sent on the authorize URL and the code exchange) |
| Code comes back in another callback field | `"code_param": "spapi_oauth_code"` |
| Authorize URL keyed by another id, without the standard fields | `"authorize_params": { "application_id": "{settings.application_id}" }`, `"authorize_omit": ["client_id", "redirect_uri", "response_type"]` |
| Vendor sends the browser to the app's log-in URL before the callback | `"login_hop": { "next_param": "amazon_callback_uri", "next_hosts": ["amazon.com"], "pass": ["amazon_state"] }` (served at `/integrations/<name>/callback/login`) |
| Client id and secret, or the request time, in a header on every call | `"default_headers": { "x-api-key": "{client_id}:{client_secret}", "x-amz-date": "{request_time}" }` (headers only; `{client_secret}` makes the profile use `client_secret`) |

#### Private Key JWT (`private_key_jwt`)
Used by Apple, Box, and enterprise platforms where the client signs a JWT assertion with a private key:

```json
"token_auth": "private_key_jwt",
"jwt": {
  "as": "client_assertion",
  "algorithm": "ES256",
  "lifetime": 300,
  "claims": {
    "iss": "{client_id}",
    "sub": "{client_id}",
    "aud": "{token_url}"
  },
  "header": {
    "kid": "{settings.key_id}"
  }
}
```

#### Token Revocation (`auth.revoke_url` & `auth.revoke`)
If the vendor supports RFC 7009 revocation, specifying `"revoke_url": "https://..."` is sufficient. If the vendor uses custom revocation semantics:

```json
"revoke_url": "https://api.github.com/applications/{client_id}/grant",
"revoke": {
  "method": "DELETE",
  "client_auth": "basic",
  "format": "json",
  "token_param": "access_token",
  "token": "access"
}
```

#### API Key (`auth.type: "api_key"`)
Used for static API keys. Configure where the key is injected:

| Vendor Requirement | Configuration |
|---|---|
| `Authorization: Bearer <key>` | `"key": { "in": "header", "name": "Authorization", "prefix": "Bearer " }` |
| Custom Header | `"key": { "in": "header", "name": "X-Postmark-Server-Token" }` |
| Query Parameter | `"key": { "in": "query", "name": "api_key" }` |
| HTTP Basic (Key as Username) | `"key": { "in": "basic", "password": "X" }` |
| HTTP Basic (Key as Password) | `"key": { "in": "basic", "username": "api" }` or `"{settings.account_sid}"` |

---

### Step 4: Declare Secrets (`secrets`)

Every profile has a `secrets` section. It names, under **Kirak's names**, exactly the secrets the service needs, and maps the vendor's own name onto each one. Kirak knows what to do with each name, so you cannot invent one: a vendor's "Signing Secret", "Secret Token" or "Webhook signing key" is always `webhook_secret`.

| Kirak name | Declare it when | Vendor examples (`label`) |
|---|---|---|
| `client_secret` | `token_auth` is `basic` (the default) or `body`; or `call_with` is `client_secret`; or a revoke's `client_auth` (`basic`, `body`, `secret_header`) or `webhooks.secret: "client_secret"` uses it | Client secret, App secret (Dropbox), Consumer Secret (Salesforce), Application secret (Square) |
| `private_key` | `token_auth` is `private_key_jwt` | Private key (PEM) (Okta) |
| `webhook_secret` | the profile has `webhooks` checked with the instance's webhook secret (not `kind: "public_key"`, not `secret: "client_secret"`) | Signing secret (Stripe, Linear), Secret Token (Zoom), Signature key (Square) |
| `api_key` | every `api_key` profile | Secret key (Stripe), Server API token (Postmark), Auth Token (Twilio) |

Each entry has two fields, both required:
- `label`: what the vendor calls the secret on its own screens, copied exactly ("Consumer Secret", not "client secret").
- `where`: a short click path to find or create it, in the vendor's own words, up to 300 characters: `"Stripe Dashboard > Developers > API keys > Secret key"`. Add what the user must know at that spot, such as "(shown once)" or "(sk_test_... while you build)".

```json
"secrets": {
  "api_key": {"label": "Secret key", "where": "Stripe Dashboard > Developers > API keys > Secret key (sk_test_... while you build)"},
  "webhook_secret": {"label": "Signing secret", "where": "Stripe Dashboard > Developers > Webhooks > your endpoint > Signing secret (whsec_...)"}
}
```

Rules:
1. **Exactly the secrets the profile uses.** Validation derives the list from the rest of the profile and fails (`integration_profile_secrets`) when one the profile uses is missing or one it declares is never used. Write `auth` and `webhooks` first, then the `secrets` that follow from them.
2. **No `required` field.** It follows from the name: `webhook_secret` is never required (only an app that takes webhooks needs it), and `api_key` is required only when the instance's `key_owner` is `app`.
3. **A public client** (`"token_auth": "none"`) declares no `client_secret`; a profile that uses no secret at all has `"secrets": {}`.
4. **Values that are not secret are `settings`**, not secrets: an account SID, a region, a domain, a public key (Discord's `public_key` scheme reads a setting).
5. **Keep it consistent with `setup.md`:** the label and click path name the same screen the setup steps walk through. `kirak env`, `kirak validate` and `kirak integrations list` show this text next to a secret that is not set.

---

### Step 5: Placeholders, Host Security & Dynamic Routing

> [!IMPORTANT]
> **SSRF Protection & Token Exfiltration Prevention:**
> Kirak checks placeholder safety statically and at runtime. A placeholder value becomes part of the target URL where user tokens are sent. Loose regexes allow malicious actors to hijack requests.

#### The Placeholder Scopes:
1. `{settings.<name>}`: Declared in the `settings` block; configured statically by the developer in `kirak.json`.
2. `{connect.<name>}`: Declared in the `connect` block; provided ephemerally by the client when calling `POST /integrations/<name>/connect`.
3. `{connection.<name>}`: Declared in the `connection` block; saved permanently with the connection in Kirak's database.
4. `{client_id}`: The client ID of the OAuth app (only permitted in URL paths, queries, or headers of `oauth2` profiles; never in hostnames).
5. `{client_secret}` and `{request_time}`: only in `api.default_headers`. The first is the OAuth app's client secret (`oauth2` profiles only); the second is the time of each request, in UTC, ISO 8601 basic format (`20190430T123600Z`).

#### The "Ephemeral Connect Bridge" Rule:
`{connect.<name>}` exists **only during the initial authorization flow** (until code exchange). It **does not exist** when subsequent API calls, token refreshes, or revocations run.
Therefore:
- `refresh_url`, `revoke_url`, `api.base_url`, `api.allowed_hosts`, and `default_headers` **cannot** use `{connect.<name>}`.
- You must bridge the value into `connection` using `"from": "connect"`.

#### Mapping a Value to a Host (`map`)
When the vendor names the user's region with a code (Zoho's `location=eu` on the callback) and each region has
its own API host, a connection value can map the code to the host instead of taking it whole. A `map` replaces
the `pattern`: only its own values are ever produced, and a code that is not in it fails the connect. List only
the codes and hosts the vendor documents.

```json
"connection": {
  "api_host": {
    "from": "callback",
    "key": "location",
    "map": {"us": "projects.zoho.com", "eu": "projects.zoho.eu", "ca": "projects.zohocloud.ca"}
  }
},
"api": {"base_url": "https://{connection.api_host}/api/v3"}
```

#### Example: Dynamic Multi-Tenant Subdomain (Shopify Pattern)

```json
"connect": {
  "shop": {
    "description": "Shop subdomain (e.g. 'my-store' in my-store.myshopify.com)",
    "pattern": "^[a-zA-Z0-9-]{1,63}$"
  }
},
"connection": {
  "shop": {
    "from": "connect",
    "key": "shop",
    "pattern": "^[a-zA-Z0-9-]{1,63}$"
  }
},
"auth": {
  "authorize_url": "https://{connect.shop}.myshopify.com/admin/oauth/authorize",
  "token_url": "https://{connect.shop}.myshopify.com/admin/oauth/access_token",
  "refresh_url": "https://{connection.shop}.myshopify.com/admin/oauth/access_token"
},
"api": {
  "base_url": "https://{connection.shop}.myshopify.com/admin/api/2026-01"
}
```

---

### Step 6: Identity and Multi-Tenant Workspaces (`account` & `sites`)

#### Identifying Who Connected (`account`)
Kirak records who authorized the connection for display in user dashboards:
- **From API Request (`from: "request"`):** (Most common) Calls the vendor's `/me` or `/user` endpoint using the new access token.
- **From Token Response (`from: "token"` or `"id_token"`):** When the token payload already contains the account ID (e.g., Slack's `authed_user.id`).
- **From Connection Data (`from: "connection"`):** When a saved connection property identifies the account (e.g., `shop`).

```json
"account": {
  "from": "request",
  "url": "https://api.github.com/user",
  "id": "id",
  "label": "{login} ({name})"
}
```

#### Multi-Tenant Organization Picker (`sites`)
When a single OAuth grant gives access to multiple organizations, workspaces, or cloud instances (e.g., Atlassian Cloud, Xero, Harvest):
1. Declare `sites` to point to the endpoint listing available tenants.
2. In `connection`, extract tenant parameters `"from": "site"`.

```json
"sites": {
  "url": "https://api.atlassian.com/oauth/token/accessible-resources",
  "id": "id",
  "label": "name",
  "default": "is_default"
},
"connection": {
  "cloud_id": {
    "from": "site",
    "path": "id",
    "pattern": "^[a-f0-9-]{36}$"
  }
},
"api": {
  "base_url": "https://api.atlassian.com/ex/jira/{connection.cloud_id}/rest/api/3"
}
```

---

### Step 7: API Layer, Paging, Rate Limiting & Errors

#### API Configuration (`api`)
- `base_url`: Root endpoint for all relative proxy paths.
- `allowed_hosts`: Additional vendor domains reachable via proxy (e.g. `uploads.vendor.com`, regional CDNs).
- `default_headers`: Headers automatically attached to every proxied call (e.g. `X-API-Version`, `Accept`).
- `default_params`: Query parameters added to every call, with the same placeholders and checks as `default_headers`; a call's own parameter of the same name wins. Use it when the vendor needs an id on every request, such as Zoho Books' `organization_id` from the active site: `"default_params": {"organization_id": "{connection.organization_id}"}`.

#### Error Protocol Handling (`api.errors`)
Detects errors returned inside HTTP 200 responses:
- `success_path`: Dotted path to boolean indicating success (e.g., Slack's `{"ok": true}`).
- `errors_path`: Dotted path for GraphQL error lists (e.g., `errors`).
- `token_invalid`: Array of error strings indicating token expiration (triggers automatic refresh).
- `scope_missing`: Array of error strings indicating missing permissions.

```json
"api": {
  "base_url": "https://slack.com/api",
  "errors": {
    "success_path": "ok",
    "code_path": "error",
    "token_invalid": ["invalid_auth", "token_expired", "token_revoked"],
    "scope_missing": ["missing_scope", "not_allowed_token_type"]
  }
}
```

#### Pagination Styles (`pagination`)
Configures automatic pagination in the Kirak proxy:

| Vendor Style | Configuration Example |
|---|---|
| **RFC 5988 Link Header** | `{"style": "link_header", "size_param": "per_page", "max_size": 100}` |
| **Cursor (in Body/Query)** | `{"style": "cursor", "param": "starting_after", "next": "paging.cursors.after", "items_path": "data"}` |
| **Cursor from Last Item ID** | `{"style": "cursor", "param": "after", "next_from_last": "id", "items_path": "items"}` |
| **Full Next URL** | `{"style": "next_url", "next": "pagination.next_url"}` |
| **Offset & Limit** | `{"style": "offset", "offset_param": "offset", "size_param": "limit", "items_path": "results"}` |
| **Page Number** | `{"style": "page", "param": "page", "first": 1, "size_param": "per_page"}` |

#### Rate Limiting (`rate_limit`)
Declares rate-limit headers so the proxy automatically tracks quotas and handles `429` backoff:
- `status`: Array of HTTP statuses indicating throttling (usually `[429]`, sometimes `[403, 429]`).
- `retry_after`: Response header indicating seconds to wait.
- `remaining` / `limit` / `reset` / `reset_epoch`: Headers indicating quota status.
- `used`: Calls already used; without `remaining`, Kirak counts the calls left as `limit` less `used`.
- Each of these is a header name, when the header's whole value is the number or time, or
  `{"header": "...", "pattern": "..."}` when the number sits inside text: the pattern is a regular expression
  searched in the value, and its first capture group (the whole match when it has none) is read. Test every
  pattern against the vendor's documented sample values; a value that does not match is simply not read.
  - Shopify `X-Shopify-Shop-Api-Call-Limit: 32/40`: `"used": {"header": "X-Shopify-Shop-Api-Call-Limit", "pattern": "(\\d+)\\s*/"}`,
    `"limit": {"header": "X-Shopify-Shop-Api-Call-Limit", "pattern": "/\\s*(\\d+)"}`.
  - Salesforce `Sforce-Limit-Info: api-usage=18/5000`: patterns `api-usage=(\\d+)/` and `api-usage=\\d+/(\\d+)`.
  - Two windows in one header (Strava `X-RateLimit-Limit: 600,30000`, 15 minutes then a day): two `limits`
    entries, one reading `^\\s*(\\d+)\\s*,` and one `,\\s*(\\d+)\\s*$`.
- `bucket`: For route-bucketed rate limits (e.g., Discord's `X-RateLimit-Bucket`).

---

### Step 8: Webhooks Engineering

Map the vendor's signature verification recipe field-by-field:

| Vendor Recipe Specification | Schema Mapping |
|---|---|
| Header containing HMAC signature | `signature.header: "X-Hub-Signature-256"` |
| Signature passed in JSON payload | `signature.path: "signature.token"` |
| Hash algorithm | `signature.algorithm`: `"hmac-sha256"` (or `"hmac-sha1"`, `"hmac-sha512"`) |
| Digest encoding | `signature.encoding`: `"hex"` or `"base64"` |
| Prefix in signature header | `signature.prefix: "sha256="` |
| What is signed | `signature.signed`: Template string (see below) |
| Multi-part header (e.g. `t=1700...,v1=hex`) | `signature.parts: {"timestamp": "t", "signature": "v1"}` |
| Timestamp verification window | `signature.timestamp: {"tolerance": 300, "unit": "s"}` |
| Base64-encoded secret with prefix | `signature.secret_encoding: "base64"`, `signature.secret_prefix: "whsec_"` |
| Ed25519 Public Key Signature | `signature.kind: "public_key"`, `signature.signed: "{timestamp}{body}"` |
| Static Shared Secret Header | `signature.kind: "token"` (Warned during validation; use HMAC whenever supported) |

#### Available Placeholders in `signature.signed`:
- `{body}`: Raw request payload bytes.
- `{timestamp}`: Timestamp string extracted from header or body.
- `{method}`: HTTP method in uppercase (`POST`).
- `{url}`: Full public webhook URL (`https://app.example.com/integrations/{name}/webhooks`).
- `{header.<name>}`: Request header value (e.g., `{header.webhook-id}`).
- `{body.<path>}`: Dotted path inside JSON body (e.g., `{body.timestamp}`).
- `{form_sorted}`: Form payload keys and values sorted alphabetically (Twilio).

#### Webhook Handshakes (`webhooks.handshake`)
Some providers perform an automated verification challenge when registering the webhook endpoint:
- **`query`**: Echoes a query parameter as plain text (e.g., Facebook / Instagram `hub.challenge`).
- **`header`**: Echoes a request header as plain text (e.g., Front `x-front-challenge`).
- **`body`**: Echoes a JSON body field back as JSON (e.g., Slack `{"challenge": "..."}`).
- **`hmac`**: Answers a challenge with an HMAC digest (e.g., Zoom `endpoint.url_validation`).
- **`fixed`**: Answers with a static JSON payload (e.g., Discord ping `{"type": 1}`).

---

### Step 9: Edge Cases & Schema Gaps

When a provider uses an unusual API pattern that cannot be expressed cleanly:
1. **Search existing profiles:** Review `profiles/` for existing solutions to similar quirks.
2. **Do not approximate or fabricate fields:** Omit the unsupported feature rather than corrupting profile schema validation.
3. **Document in `notes`:** Clearly state what the vendor does and what Kirak does not yet automate.
4. **Report the gap:** Include vendor documentation URLs and exact payload snippets in your PR or report so maintainers can expand the runtime schema.

---

### Step 10: Notes and Examples

- **`notes`:** Short, clear bullet points documenting non-obvious facts:
  - Token expiration windows and refresh token rotation.
  - Multi-tenancy quirks or unusual permission models.
  - Verification status line (mandatory as the last entry).
- **`examples`:** 2 to 3 typical API calls showing common read operations. A POST, PUT or PATCH example carries its JSON `body` (GraphQL, search and write calls), so the call is complete as shown:

```json
"examples": [
  {
    "title": "List all active projects",
    "method": "GET",
    "path": "/projects?status=active"
  },
  {
    "title": "Get issue details",
    "method": "GET",
    "path": "/issues/{issue_id}"
  },
  {
    "title": "Search issues",
    "method": "POST",
    "path": "/issues/search",
    "body": {"query": "status = open", "limit": 20}
  }
]
```

---

## 6. Authoring Companion Files (`meta.json` & `setup.md`)

### `meta.json`
Provides metadata for the Kirak catalog card:

```json
{
  "description": "Connect to Linear to manage issues, sync team roadmaps, and automate project tracking.",
  "category": "project-management",
  "tags": ["issues", "roadmaps", "sprints"],
  "maintainer": {
    "type": "community",
    "github": "your-github-username"
  }
}
```

#### Valid Categories:
`crm`, `finance`, `commerce`, `marketing`, `communication`, `workspace`, `project-management`, `knowledge`, `files`, `data`, `developer-tools`, `support`, `hr`, `analytics`, `content`, `social`, `ai`, `other`.

---

### `setup.md`
A markdown guide detailing how human developers register credentials in the vendor's developer console.

#### Strict Rules for `setup.md`:
1. **Frontmatter is mandatory:** Must contain `provider_docs: https://...` pointing to the vendor's setup page.
2. **No Raw HTML:** `<details>`, `<summary>`, `<br>`, and `<img>` tags are strictly prohibited.
3. **Use Templated Placeholders Only:** Never write hardcoded URLs or dummy credentials. Kirak dynamically fills placeholders for developers.

#### Allowed Placeholders in `setup.md`:

| Placeholder | Rendered Output |
|---|---|
| `{{redirect_uri}}` | `https://<app-domain>/integrations/<name>/callback` |
| `{{instance}}` | The integration instance name configured in `kirak.json` |
| `{{kirak_json.client_id}}` | Where the Client ID goes in `kirak.json` (OAuth2) |
| `{{env.client_secret}}` | Environment variable name for Client Secret (OAuth2) |
| `{{env.api_key}}` | Environment variable name for API Key (`api_key`) |
| `{{env.webhook_secret}}` | Environment variable name for Webhook Signing Secret |
| `{{env.private_key}}` | Environment variable name for Private Key (`private_key_jwt`) |
| `{{scopes}}` | Formatted list of default scopes and their descriptions |
| `{{kirak_json.settings.<key>}}` | Setting key configured under the instance in `kirak.json` |

#### Example `setup.md`:

```markdown
---
provider_docs: https://developers.linear.app/docs/oauth/authentication
---

1. Log in to your **Linear** workspace and navigate to **Settings** > **API** > **Applications**.
2. Click **Create Application**.
3. In the **Callback URLs** field, enter:
   `{{redirect_uri}}`
4. Select the required permissions:
   {{scopes}}
5. Copy the generated **Client ID** and add it to your `kirak.json`:
   `{{kirak_json.client_id}}`
6. Copy the **Client Secret** and add it to your `.env` file:
   `{{env.client_secret}}`
```

---

### `logo.svg` (Optional)
If adding a custom SVG brand icon:
- File size must be under **32 KB**.
- Must contain valid `<svg>` root element with `viewBox`.
- **Prohibited:** `<script>`, `<image>`, `data:image/` inline base64, `<foreignObject>`, `href="http..."`, or `onload=` event handlers.

---

## 7. Testing & Verification Toolkit

Run each testing tier possible and record the results in your report:

### Tier 1: Repository Static Validation (Mandatory)
Run the repo validation suite against schemas and Kirak profile rules:

```bash
pip install "jsonschema>=4.18"
python scripts/validate.py
```

If you have a local checkout of the Kirak runtime (`kirak`), include it in `PYTHONPATH` to activate runtime validation checks:

```bash
PYTHONPATH=/path/to/kirak python scripts/validate.py
```

The run must complete with `N profile(s) OK`.

---

### Tier 2: Offline Recipe Testing (Python Simulation)
When the vendor provides sample webhook payloads or token responses in their documentation, verify them offline using Kirak's core parsing utilities.

#### A. Webhook Signature Verification Test
Verify HMAC signature parsing against vendor-documented test signatures:

```python
import json, sys
from kirak.core.webhooks import WebhookRejected, scheme_from_config, verify_signature

profile = json.load(open("profiles/<name>/profile.json", encoding="utf-8"))
scheme = scheme_from_config(profile["webhooks"]["signature"])

SECRET = "vendor_test_secret"
BODY = b'{"event":"test","id":123}'
HEADERS = {
    "X-Vendor-Signature-256": "sha256=expected_hex_digest",
    "X-Vendor-Timestamp": "1700000000"
}
URL = "https://example.com/integrations/<name>/webhooks"

# 1. Verify valid payload passes
verify_signature(scheme, secret=SECRET, headers=HEADERS, body=BODY, method="POST", url=URL)
print("Valid sample: ACCEPTED")

# 2. Verify tampered payload fails
try:
    verify_signature(scheme, secret=SECRET, headers=HEADERS, body=BODY + b"tampered", method="POST", url=URL)
    print("Tampered payload: FAILED (tampered body was accepted!)")
except WebhookRejected:
    print("Tampered payload: REJECTED (verification works correctly)")
```

#### B. Token Response & Account ID Path Test
Verify that token extraction paths and account identifiers resolve correctly:

```python
import json
from kirak.integrations.tokens import dotted, parse_token_response

profile = json.load(open("profiles/<name>/profile.json", encoding="utf-8"))
auth = profile["auth"]

# Vendor documented sample responses
VENDOR_TOKEN_SAMPLE = {
    "access_token": "sample_access_token",
    "token_type": "Bearer",
    "expires_in": 3600,
    "refresh_token": "sample_refresh_token",
    "scope": "read:profile write:data"
}
VENDOR_ME_SAMPLE = {
    "id": "usr_998877",
    "email": "developer@example.com",
    "name": "Jane Doe"
}

# Test token parsing
fields = {k: auth[k] for k in ("refresh_token_path", "expires_in_path", "expires_at_path", "scope_path") if k in auth}
tokens = parse_token_response(VENDOR_TOKEN_SAMPLE, auth.get("token_path", "access_token"), fields)

print("Parsed credentials:", sorted(tokens.credentials))
print("Expires in (seconds):", tokens.expires_in)
print("Granted scopes:", tokens.granted_scopes)

# Test account resolution
account_id = dotted(VENDOR_ME_SAMPLE, profile["account"]["id"])
print("Resolved account ID:", account_id)
assert account_id is not None, "Failed to resolve account.id from vendor sample!"
```

---

### Tier 3: Live Verification Protocol (Requires Live Vendor Account)
*Only execute this tier if provided with a live developer account or paired with a human engineer:*

1. **Configure test application:** In a local Kirak test app, copy `profile.json` into `integrations/<name>.json`.
2. Add instance to `kirak.json`:
   ```json
   {
     "integrations": {
       "my_service": {
         "profile": "<name>",
         "client_id": "YOUR_TEST_CLIENT_ID"
       }
     }
   }
   ```
3. Set the secrets in `.env`, e.g. `KIRAK_INTEGRATION_MY_SERVICE_CLIENT_SECRET=YOUR_SECRET`. Run `kirak env` first: it lists each secret the profile declares with its label and where text, which checks that text against the vendor's console.
4. **Validate project configuration:** Run `kirak validate`.
5. **Check credentials:** Run `kirak integrations check my_service`.
6. **Initiate OAuth connect:** Call `POST /integrations/my_service/connect` and complete the browser consent flow.
7. **Verify token verification:** Call `POST /integrations/my_service/connections/{id}/check`. Verify `verified: true` and `missing_scopes: []`.
8. **Test API Proxy:** Call `GET /integrations/my_service/proxy?path=/me` and verify expected response.
9. **Update notes:** Change the final note to `"Checked against a live account on YYYY-MM-DD."`

---

## 8. Agent Pre-Submission Checklist

Before finalizing your work or submitting a pull request, verify each item:

- [ ] **No Hallucinated Data:** Every endpoint, parameter, and header in `profile.json` corresponds to a cited vendor documentation URL.
- [ ] **Secrets Declared:** `secrets` lists exactly the secrets the profile uses, under Kirak's names, each with the vendor's `label` and a `where` click path that matches `setup.md`.
- [ ] **Host Whitelist:** Every host in `authorize_url`, `token_url`, `api.base_url`, and `api.allowed_hosts` belongs exclusively to the vendor.
- [ ] **Strict Regex Patterns:** Every placeholder in `settings`, `connect`, and `connection` has a strict anchoring pattern (`^[...]$`).
- [ ] **Ephemeral Connect Bridge:** `{connect.x}` is never used in `api.base_url`, `refresh_url`, or `revoke_url`; values are properly mapped through `connection`.
- [ ] **Minimal Default Scopes:** `scopes.default` contains only the minimal permissions required for `verify` and standard reads.
- [ ] **Descriptive Known Scopes:** Every scope in `scopes.known` describes what permission it grants to an application.
- [ ] **Notes Audit:** `notes` details token expiration, rotation, rate limits, quirks, and ends with the dated testing status line.
- [ ] **Companion Files Complete:** `meta.json` has a valid category from `CONTRIBUTING.md`, and `setup.md` contains frontmatter and uses only whitelisted placeholders.
- [ ] **Zero Raw HTML:** `setup.md` contains no HTML tags (`<details>`, `<summary>`, `<br>`, etc.).
- [ ] **Validation Clean:** `python scripts/validate.py` passes with zero errors.
- [ ] **Zero Secrets:** No real API keys, client secrets, or personal data exist in any file.
