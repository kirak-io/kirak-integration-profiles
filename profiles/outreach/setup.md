---
provider_docs: https://developers.outreach.io/api/oauth/
---

1. Sign in to the [Outreach Developer Portal](https://developers.outreach.io/) and create an app under **My apps**.
2. In the app's **API access** tab, add the redirect URI `{{redirect_uri}}` and choose the scopes your app needs. At least: {{scopes}}
3. Copy the OAuth credentials. The client secret is shown once; use **Regenerate** for a new one.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
5. Development credentials are for testing only. Publish the app for Outreach's review to get production credentials for your users.
6. For webhooks, create one with `POST /webhooks` and set its `secret` attribute; put the same secret in the environment as `{{env.webhook_secret}}`.
