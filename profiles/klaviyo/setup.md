---
provider_docs: https://developers.klaviyo.com/en/docs/create_a_public_oauth_app
---

1. In Klaviyo, open [Manage apps](https://www.klaviyo.com/manage-apps) and select **Create app** (owner, admin or manager role).
2. Name the app and save the client ID and client secret. The secret is not shown again, though you can generate a new one.
3. Set the scopes your app needs (space-separated). At least: {{scopes}}
4. Add the redirect URL `{{redirect_uri}}`.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. For system webhooks (Advanced KDP customers and app partners), put the webhook's secret key in the environment as `{{env.webhook_secret}}`.
