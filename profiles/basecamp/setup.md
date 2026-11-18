---
provider_docs: https://github.com/basecamp/bc-api/blob/master/sections/authentication.md
---

1. Register the app at [launchpad.37signals.com/integrations](https://launchpad.37signals.com/integrations) with the redirect URI `{{redirect_uri}}`.
2. Copy the client_id and client_secret.
3. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
4. Set `{{kirak_json.settings.user_agent}}` to your app's name and a link or email, such as `My App (dev@example.com)`; Basecamp rejects requests without it.
