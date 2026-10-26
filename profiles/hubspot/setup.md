---
provider_docs: https://developers.hubspot.com/docs/apps/developer-platform/build-apps/authentication/oauth/working-with-oauth
---

1. Sign in to your [HubSpot developer account](https://developers.hubspot.com/) and create an app.
2. On the app's **Auth** settings, add `{{redirect_uri}}` as a redirect URL.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
