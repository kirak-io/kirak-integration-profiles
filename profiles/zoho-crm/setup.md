---
provider_docs: https://www.zoho.com/crm/developer/docs/api/v8/oauth-overview.html
---

1. In the [Zoho API Console](https://api-console.zoho.com/), add a **Server-based Application**.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. One instance serves users of every Zoho data center: the callback names the user's, and Kirak exchanges the code there. For users outside the data center the app was created in, turn on the client's multi-DC setting in the API Console (check the current Zoho docs for where it is). `{{kirak_json.settings.accounts_host}}` only sets where users first sign in (default `accounts.zoho.com`).
