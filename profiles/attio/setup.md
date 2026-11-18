---
provider_docs: https://docs.attio.com/rest-api/tutorials/connect-an-app-through-oauth
---

1. Open the [Attio developer console](https://build.attio.com), click **New app**, enter a name and slug, and click **Create app**.
2. In the app's **OAuth** tab, enable OAuth 2.0 and add the redirect URI `{{redirect_uri}}`.
3. In the **Scopes** tab, choose the scopes your app needs (such as `record_permission:read`).
4. Copy the client ID and client secret from the OAuth tab.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. For webhooks, create one with `POST /webhooks` (scope `webhook:read-write`). The response holds the secret once, in `data.secret`; put it in the environment as `{{env.webhook_secret}}`.
