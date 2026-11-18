---
provider_docs: https://developers.salesloft.com/docs/platform/api-basics/oauth-authentication/
---

1. Sign in at [accounts.salesloft.com](https://accounts.salesloft.com/oauth/applications) and open **Your Applications** > **OAuth Applications** > **Create New**.
2. Choose the application type and the **Authorization Code** grant, and choose the scopes your app needs.
3. Add `{{redirect_uri}}` to the Redirect URIs.
4. Copy the **Application Id(Client Id)** and **Secret(Client Secret)**.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. For webhooks, subscribe with `POST /webhook_subscriptions` and put the subscription's callback token in the environment as `{{env.webhook_secret}}`.
