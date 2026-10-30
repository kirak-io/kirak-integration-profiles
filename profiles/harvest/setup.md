---
provider_docs: https://help.getharvest.com/api-v2/authentication-api/authentication/authentication/
---

1. In [Harvest Developers](https://id.getharvest.com/developers), create an **OAuth2 Application**.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Copy the client ID and the client secret.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
5. A user with several Harvest accounts can switch the active one after connecting (the connection's sites).
