---
provider_docs: https://developer.zendesk.com/api-reference/ticketing/oauth/grant_type_tokens/
---

1. In Zendesk Admin Center, open **Apps and integrations** > **APIs** > **OAuth Clients** and add a client.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. Each customer connects their own Zendesk: your app passes their subdomain (the part before `.zendesk.com`) when it starts the connect.
