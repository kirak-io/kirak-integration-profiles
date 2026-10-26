---
provider_docs: https://mailchimp.com/developer/marketing/guides/access-user-data-oauth-2/
---

1. Sign in to Mailchimp and open your profile's **Extras** > **Registered apps**.
2. Choose **Register an app** and fill in the app details.
3. Set the redirect URI to `{{redirect_uri}}`.
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
