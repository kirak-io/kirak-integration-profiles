---
provider_docs: https://developer.intuit.com/app/developer/qbo/docs/develop/authentication-and-authorization/oauth-2.0
---

1. Sign in to the [Intuit developer portal](https://developer.intuit.com/) and create an app for **QuickBooks Online and Payments**.
2. Pick the scopes. At least: {{scopes}}
3. Under **Keys & credentials**, add `{{redirect_uri}}` as a redirect URI. Development and production keys are separate; use the production ones for live companies.
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
