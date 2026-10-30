---
provider_docs: https://developer.monday.com/apps/docs/oauth
---

1. In monday.com, open the **Developers** center and create an app.
2. Under **OAuth**, add the redirect URL `{{redirect_uri}}` and choose the scopes your app needs. At least: {{scopes}}
3. Copy the client ID and the client secret.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
