---
provider_docs: https://developer.deel.com/api/stable/oauth
---

1. In Deel, open **More** > **Developer** > **Apps** and click **Create new app**.
2. Choose **Organization App** (or **Personal App**), and enter a name, description and logo.
3. Set the redirect URI to `{{redirect_uri}}`.
4. Copy the **Client ID** and the **Client Secret**. The secret is shown only once.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. Request the scopes your app needs. At least: {{scopes}}
7. For webhooks, open **Settings** > **Developer Center** > **Webhooks**, click **Create Webhook**, and enter your endpoint. Copy the signing key (shown once) into the environment as `{{env.webhook_secret}}`.
