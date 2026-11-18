---
provider_docs: https://docs.apollo.io/docs/use-oauth-20-authorization-flow-to-access-apollo-user-information-partners
---

1. In Apollo, open **Settings** > **Integrations** > **API Keys** and click **OAuth registration**.
2. Enter the **App Name** and **App Logo**, and set the **OAuth Redirect URL** to `{{redirect_uri}}` (https only).
3. Choose the **Scopes** your app needs. At least: {{scopes}}
4. Click **Submit** and wait for Apollo to approve the registration.
5. Copy the client ID and secret. The secret is shown only when it is generated.
6. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
