---
provider_docs: https://developers.google.com/google-ads/api/docs/get-started/dev-token
---

1. In the Google Cloud Console, enable the Google Ads API for your project and check its access level on the Google Ads API overview page (Test access works only with test accounts; apply for Explorer, Basic or Standard).
2. Under **APIs & Services** > **Credentials**, create an OAuth client of type Web application and add `{{redirect_uri}}` as an authorized redirect URI.
3. Copy the client ID and client secret.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
5. The scope asked for: {{scopes}}
6. To call client accounts through a manager account, add a `login-customer-id` header (the manager's id, digits only) to the instance.
