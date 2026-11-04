---
provider_docs: https://developer.atlassian.com/cloud/bitbucket/oauth-2/
---

1. In Bitbucket, open a workspace's **Settings** > **OAuth consumers** and add a consumer.
2. Set the callback URL to `{{redirect_uri}}` and tick the permissions your app needs (at least Account read).
3. Copy the key (the client ID) and the secret.
4. Put the key in kirak.json as `{{kirak_json.client_id}}`, and the secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
