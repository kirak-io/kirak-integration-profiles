---
provider_docs: https://dev.twitch.tv/docs/authentication/getting-tokens-oauth/
---

1. In the [Twitch developer console](https://dev.twitch.tv/console/apps), register an application of category **Website Integration**.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
