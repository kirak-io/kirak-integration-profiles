---
provider_docs: https://projects.zoho.com/api-docs
---

1. In the [Zoho API Console](https://api-console.zoho.com/), add a **Server-based Application**.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. For users outside the data center the client was created in, turn on **Multi DC** in the client's settings in the API Console.
7. Calls go to the user's active portal; a user with several portals can switch it on the connection. The Projects host of the user's data center (us, eu, in, au, jp, cn, sa, uk or ca) is detected automatically; ae and sg are not yet supported.
