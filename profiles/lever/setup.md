---
provider_docs: https://hire.lever.co/developer/oauth
---

1. Get a **Lever Integrator Sandbox** account from Lever to build and test the integration.
2. In Lever, open **Settings** > **Integrations and API** and register your app: a name, a description (20 to 140 characters), a square logo URL and the scopes it needs. At least: {{scopes}}
3. Set the callback URL to `{{redirect_uri}}`. Lever takes one callback URL.
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. For webhooks, a Super Admin opens **Settings** > **Integrations and API** > **Webhooks**, adds your HTTPS endpoint, and generates a signing token. Put the token in the environment as `{{env.webhook_secret}}`.
