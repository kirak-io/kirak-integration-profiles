---
provider_docs: https://docs.discord.com/developers/topics/oauth2
---

1. In the [Discord Developer Portal](https://discord.com/developers/applications), create an application.
2. Under **OAuth2**, add the redirect `{{redirect_uri}}`.
3. Copy the client ID and the client secret.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
