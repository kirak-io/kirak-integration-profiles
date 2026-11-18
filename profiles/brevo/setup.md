---
provider_docs: https://developers.brevo.com/docs/oauth-integration-guide
---

1. Create a private OAuth app in Brevo and register the redirect URL `{{redirect_uri}}` exactly.
2. Choose the scopes your app needs. At least: {{scopes}}
3. Copy the client ID and client secret.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
5. Before other Brevo accounts can authorize the app, Brevo reviews it as a public app.
