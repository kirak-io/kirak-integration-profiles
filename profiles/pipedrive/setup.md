---
provider_docs: https://pipedrive.readme.io/docs/marketplace-oauth-authorization
---

1. In Pipedrive's [Developer Hub](https://developers.pipedrive.com/), create a private or public app.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Choose the scopes in the app's settings (they are not sent by Kirak).
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
