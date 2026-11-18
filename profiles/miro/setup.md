---
provider_docs: https://developers.miro.com/docs/getting-started-with-oauth
---

1. In Miro, open [Your apps](https://miro.com/app/settings/user-profile/apps) (you need a Developer team) and create an app.
2. Choose the permission scopes the app needs (such as boards:read) and add `{{redirect_uri}}` as a redirect URI.
3. To get expiring tokens with refresh tokens, enable that option when creating the app.
4. Copy the **Client ID** and the client secret from **App Credentials**.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
