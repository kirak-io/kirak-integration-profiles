---
provider_docs: https://developer.spotify.com/documentation/web-api/tutorials/code-flow
---

1. In the [Spotify developer dashboard](https://developer.spotify.com/dashboard), create an app with the **Web API**.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. While the app is in development mode, add each test user under **User Management**.
