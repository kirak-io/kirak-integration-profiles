---
provider_docs: https://developers.webflow.com/data/reference/oauth-app
---

1. In your Webflow workspace, open **Apps & Integrations** > **Develop** and create an app with the Data client.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
