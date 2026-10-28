---
provider_docs: https://developer.clickup.com/docs/authentication
---

1. In ClickUp, open **Settings** > **Apps** > **Create new app**.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Choose the Workspaces at consent (there are no scopes).
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
