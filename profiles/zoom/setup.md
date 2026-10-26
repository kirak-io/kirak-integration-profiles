---
provider_docs: https://developers.zoom.us/docs/integrations/oauth/
---

1. In the [Zoom App Marketplace](https://marketplace.zoom.us/), choose **Develop** > **Build App** and create a General app with user-managed OAuth.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Choose the scopes in the app's settings (they are not sent by Kirak).
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. For webhooks, copy the app's Secret Token into `{{env.webhook_secret}}`.
