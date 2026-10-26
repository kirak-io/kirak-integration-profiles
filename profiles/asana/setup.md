---
provider_docs: https://developers.asana.com/docs/oauth
---

1. Open the [Asana developer console](https://app.asana.com/0/my-apps) and create an app.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
