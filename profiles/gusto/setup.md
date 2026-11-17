---
provider_docs: https://docs.gusto.com/app-integrations/docs/oauth2
---

1. Sign up at the [Gusto Developer Portal](https://dev.gusto.com) and create an application under **Applications**.
2. Set the redirect URI to `{{redirect_uri}}`. Gusto generates the client ID and secret once a redirect URI is set. Wildcards and fragments are not allowed.
3. Copy the client ID and the client secret.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
5. While you build, set `{{kirak_json.settings.api_host}}` to `api.gusto-demo.com`: development runs against Gusto's demo environment.
6. Request production approval from Gusto. Gusto sets the app's scopes in its review. Once approved, set `api_host` to `api.gusto.com`. Production redirect URI changes go through Gusto.
