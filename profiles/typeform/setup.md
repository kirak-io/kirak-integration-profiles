---
provider_docs: https://www.typeform.com/developers/get-started/applications/
---

1. In Typeform, open **Settings** > **Developer apps** and register an app.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. For webhooks, set a secret on each webhook and put the same value in `{{env.webhook_secret}}`.
