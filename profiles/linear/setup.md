---
provider_docs: https://linear.app/developers/oauth-2-0-authentication
---

1. In Linear, open **Settings** > **API** > **OAuth applications** and create an application.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. For webhooks, copy each webhook's signing secret into `{{env.webhook_secret}}`.
