---
provider_docs: https://docs.pagerduty.com/developer/register-an-app
---

1. In PagerDuty, open **Integrations** > **Developer Tools** > **App Registration** and click **New App** (Manager, Global Admin or Account Owner role).
2. In **Functionality**, add **OAuth**, choose Classic User OAuth or Scoped OAuth, keep **Confidential client** checked, and add the redirect URI `{{redirect_uri}}`.
3. Copy the client ID and client secret.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
5. For webhooks, create a v3 webhook subscription; put the secret it returns in the environment as `{{env.webhook_secret}}`.
