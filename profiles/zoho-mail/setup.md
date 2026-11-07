---
provider_docs: https://www.zoho.com/mail/help/api/using-oauth-2.html
---

1. In the [Zoho API Console](https://api-console.zoho.com/), add a **Server-based Application**.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}. To send email, add `ZohoMail.messages.CREATE` (or `ZohoMail.messages.ALL`).
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. The Mail API host in the Zoho docs is `mail.zoho.com`; users of other Zoho data centers are not covered by this profile yet.
