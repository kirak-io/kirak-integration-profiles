---
provider_docs: https://developers.pandadoc.com/reference/create-an-application
---

1. In PandaDoc, open the [Developer Dashboard](https://app.pandadoc.com/a/#/settings/api-dashboard/configuration) and create an application (production API access is needed; ask your account manager).
2. Set the redirect URI to `{{redirect_uri}}`.
3. Copy the client ID and the client secret.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
5. The scopes asked for: {{scopes}}
