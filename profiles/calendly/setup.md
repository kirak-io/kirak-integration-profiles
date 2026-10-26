---
provider_docs: https://developer.calendly.com/docs/authentication/refresh-token-rotation-guide
---

1. In the [Calendly developer portal](https://developer.calendly.com/), create an OAuth application.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Choose the scopes in the app's settings (they are not sent by Kirak).
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
