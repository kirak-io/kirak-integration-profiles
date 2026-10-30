---
provider_docs: https://auth0.com/docs/secure/tokens/access-tokens/management-api-access-tokens
---

1. In the Auth0 Dashboard, open **Applications** > **Applications** and create a **Machine to Machine** application.
2. Authorize it for the **Auth0 Management API** and grant the scopes your app needs (at least `read:tenant_settings` for the connection check).
3. Copy the domain, the client ID and the client secret.
4. In kirak.json set `"grant": "client_credentials"`, `{{kirak_json.client_id}}`, and `{{kirak_json.settings.domain}}` (the tenant domain, not a custom domain). Put the client secret in the environment as `{{env.client_secret}}`.
5. Until Kirak can send the audience itself, open **Settings** > **API Authorization Settings** and set the Default Audience to `https://<domain>/api/v2/`.
