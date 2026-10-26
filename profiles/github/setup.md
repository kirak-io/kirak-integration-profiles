---
provider_docs: https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps
---

1. On GitHub, open **Settings** > **Developer settings** > **OAuth Apps** and choose **New OAuth App** (for an organisation, use the organisation's settings).
2. Set **Authorization callback URL** to `{{redirect_uri}}`.
3. Register the app, copy the client ID, and choose **Generate a new client secret**.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
5. If your app receives GitHub webhooks, use one random secret for each webhook you create on GitHub and set the same value in the environment as `{{env.webhook_secret}}`. Kirak checks each delivery's signature with it.
