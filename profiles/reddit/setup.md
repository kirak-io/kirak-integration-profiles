---
provider_docs: https://github.com/reddit-archive/reddit/wiki/OAuth2
---

1. Open [Reddit's app preferences](https://www.reddit.com/prefs/apps) and create an app of type **web app**.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
