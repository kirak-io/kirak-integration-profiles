---
provider_docs: https://docs.sentry.io/api/auth/
---

1. Register an OAuth application with Sentry and add the redirect URI `{{redirect_uri}}`.
2. Copy the client ID and client secret.
3. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
4. The scopes asked for: {{scopes}}
