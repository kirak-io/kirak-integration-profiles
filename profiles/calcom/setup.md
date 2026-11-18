---
provider_docs: https://cal.com/docs/api-reference/v2/oauth
---

1. In Cal.com, open [Settings > Developer > OAuth](https://app.cal.com/settings/developer/oauth) and create an OAuth client with at least one scope. At least: {{scopes}}
2. Add `{{redirect_uri}}` as a redirect URI (exact match, no wildcards).
3. Wait for a Cal.com admin to approve the client, then copy the client ID and secret.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
