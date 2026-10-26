---
provider_docs: https://developers.dropbox.com/oauth-guide
---

1. Open the [Dropbox App Console](https://www.dropbox.com/developers/apps) and choose **Create app**.
2. Pick **Scoped access** and the kind of access (one folder or the full Dropbox).
3. On the **Permissions** tab, tick the scopes your app needs and submit.
4. On the **Settings** tab, add `{{redirect_uri}}` under **Redirect URIs**.
5. Copy the **App key** (the client ID) and the **App secret** (the client secret).
6. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
