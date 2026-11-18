---
provider_docs: https://developers.hellosign.com/docs/oauth/walkthrough/
---

1. In Dropbox Sign, [create an API app](https://app.hellosign.com/oauth/createAppForm) with an app name and choose its scopes.
2. Set the **OAuth callback URL** to `{{redirect_uri}}`.
3. Copy the client ID and the secret from the app's details on the API Settings page.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
5. Ask Dropbox Sign to approve the app for production before other users connect.
