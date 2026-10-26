---
provider_docs: https://airtable.com/developers/web/api/oauth-reference
---

1. Sign in to Airtable and open the [OAuth integrations page](https://airtable.com/create/oauth).
2. Choose **Register new OAuth integration** and give it a name.
3. Add `{{redirect_uri}}` as the OAuth redirect URL.
4. Under **Scopes**, tick at least these: {{scopes}}
5. Save, then choose **Generate client secret** and copy the client ID and the secret.
6. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
