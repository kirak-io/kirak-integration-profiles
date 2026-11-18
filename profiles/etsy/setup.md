---
provider_docs: https://developer.etsy.com/documentation/essentials/authentication
---

1. At [etsy.com/developers/your-apps](https://www.etsy.com/developers/your-apps), create an app.
2. Edit the app and add the callback URL `{{redirect_uri}}`. Etsy matches it exactly.
3. Copy the keystring and the shared secret from **Your apps**.
4. Put the keystring in kirak.json as `{{kirak_json.client_id}}`, and the shared secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json. Kirak sends both in the x-api-key header on every call.
5. The scopes asked for are {{scopes}}; add the ones your app needs.
