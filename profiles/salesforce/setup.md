---
provider_docs: https://help.salesforce.com/s/articleView?id=sf.remoteaccess_oauth_web_server_flow.htm
---

1. In Salesforce **Setup**, open **App Manager** and create a new **External Client App** (Salesforce's
   replacement for connected apps). It requires PKCE and refresh token rotation, which Kirak uses.
2. Turn on OAuth settings and set the callback URL to `{{redirect_uri}}`.
3. Add the OAuth scopes your app needs. At least: {{scopes}}. In Salesforce's list, `id` is "Access the identity URL service"; Kirak uses it to read the connected user's id and username.
4. Save, wait for the app to become active, and copy the **Consumer Key** (the client ID) and the **Consumer Secret** (the client secret).
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. For a sandbox org, set `{{kirak_json.settings.login_host}}` to `test.salesforce.com`.
