---
provider_docs: https://developer.okta.com/docs/guides/implement-grant-type/authcode/main/
---

1. In the Okta Admin Console, open **Applications** > **Create App Integration**, choose **OIDC** and **Web Application**.
2. Set the sign-in redirect URI to `{{redirect_uri}}` and tick the **Refresh Token** grant.
3. Under **Client Credentials**, choose **Public key / Private key**, add a key, and keep its private key (PEM). Put it in the environment as `{{env.private_key}}`. To use a client secret instead, set `"token_auth": "basic"` on the instance and put the secret in `{{env.client_secret}}`.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and set `{{kirak_json.settings.domain}}` to your Okta domain.
