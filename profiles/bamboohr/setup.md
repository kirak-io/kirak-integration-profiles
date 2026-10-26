---
provider_docs: https://documentation.bamboohr.com/docs/getting-started
---

1. In the BambooHR [Developer Portal](https://documentation.bamboohr.com/docs/getting-started), create an app.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. Each company connects its own BambooHR: your app passes the company domain (the part before `.bamboohr.com`) when it starts the connect.
