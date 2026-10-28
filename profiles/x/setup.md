---
provider_docs: https://docs.x.com/resources/fundamentals/authentication/oauth-2-0/authorization-code
---

1. In the [X developer portal](https://developer.x.com/), open your app's **User authentication settings**, choose **Web App** (confidential client).
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
