---
provider_docs: https://developer.squareup.com/docs/oauth-api/overview
---

1. In the [Square Developer Console](https://developer.squareup.com/apps), create an application.
2. Under **OAuth**, set the redirect URL to `{{redirect_uri}}` (for production and, if you use it, sandbox).
3. Copy the application ID and the application secret of the environment you use.
4. Put the application ID in kirak.json as `{{kirak_json.client_id}}`, and the secret in the environment as `{{env.client_secret}}`. For the sandbox, set `{{kirak_json.settings.host}}` to `connect.squareupsandbox.com`.
5. For webhooks, add a subscription with your app's webhook URL (`https://<your app>/integrations/<instance>/webhooks`) and copy its signature key into `{{env.webhook_secret}}`.
