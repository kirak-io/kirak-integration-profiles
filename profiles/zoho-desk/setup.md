---
provider_docs: https://desk.zoho.com/DeskAPIDocument
---

1. In the [Zoho API Console](https://api-console.zoho.com/), add a **Server-based Application**.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. For users outside the data center the client was created in, turn on **Multi DC** in the client's settings in the API Console. `{{kirak_json.settings.accounts_host}}` only sets where users first sign in (default `accounts.zoho.com`).
7. A user with several Zoho Desk organizations picks one when they consent; the connection is bound to it.
