---
provider_docs: https://developers.notion.com/docs/authorization
---

1. Open [Notion's integrations page](https://www.notion.so/profile/integrations) and create a new integration of type **Public**.
2. Set the redirect URI to `{{redirect_uri}}`.
3. Choose the integration's capabilities (read content, update content, ...). Notion sets the access here, not through scopes.
4. Copy the OAuth client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
