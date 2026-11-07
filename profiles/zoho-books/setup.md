---
provider_docs: https://www.zoho.com/books/api/v3/oauth/
---

1. In the [Zoho API Console](https://api-console.zoho.com/), add a **Server-based Application**.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. For users outside the data center the client was created in, turn on **Multi DC** in the client's settings in the API Console. `{{kirak_json.settings.accounts_host}}` only sets where users first sign in (default `accounts.zoho.com`).
7. Calls go to the user's active organization; a user with several organizations can switch it on the connection. `organization_id` is added to every call automatically.
