---
provider_docs: https://harvestdocs.greenhouse.io/
---

Greenhouse Harvest v3 has two kinds of credentials. Pick the one that fits your app.

**Your own Greenhouse account (custom integration, client credentials)**

1. In Greenhouse, open **API Credentials** and click **Create new API credentials**.
2. Select **Harvest V3 (OAuth)** and save the credential.
3. Configure the scopes your app needs on the credential. At least: {{scopes}}
4. Copy the **Client ID** and **Client Secret**.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}` and set `"grant": "client_credentials"` on the instance. Put the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.

**Customers connect their own accounts (partner integration, authorization code)**

1. Ask Greenhouse partner support for Harvest v3 partner credentials. Greenhouse issues the **Client ID** and **Client Secret** and sets the scopes.
2. Give them the redirect URL `{{redirect_uri}}`.
3. Put the client ID in kirak.json as `{{kirak_json.client_id}}` and the client secret in the environment as `{{env.client_secret}}`.
4. The user who connects must be a Site Admin for the list endpoints to work.

Greenhouse lets you rotate the client secret; the old one keeps working for up to a week.
