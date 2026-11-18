---
provider_docs: https://www.canva.dev/docs/connect/authentication/
---

1. In the [Canva Developer Portal](https://www.canva.com/developers/apps), create a public or private integration.
2. Under **Outside Canva** > **Configuration**, generate and save a client secret, and enable the scopes your app needs. At least: {{scopes}}
3. Under **Redirect URLs**, add `{{redirect_uri}}`.
4. Copy the client ID and client secret from the Credentials section.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
