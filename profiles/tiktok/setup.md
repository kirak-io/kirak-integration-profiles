---
provider_docs: https://developers.tiktok.com/doc/login-kit-web
---

1. At [TikTok for Developers](https://developers.tiktok.com/), open **Manage apps** and create an app with Login Kit.
2. In the Login Kit configuration, add the redirect URI `{{redirect_uri}}` (https, no query or fragment).
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client key and client secret from the app's **Credentials**.
5. Put the client key in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json. The client secret also checks webhook signatures.
