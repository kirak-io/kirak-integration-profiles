---
provider_docs: https://learn.microsoft.com/en-us/linkedin/shared/authentication/authorization-code-flow
---

1. In the [LinkedIn developer portal](https://www.linkedin.com/developers/apps), create an app and add the **Sign In with LinkedIn using OpenID Connect** product.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
