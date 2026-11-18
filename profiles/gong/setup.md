---
provider_docs: https://help.gong.io/docs/create-an-app-for-gong
---

1. Request a Gong developer instance through Gong's partner form. Only a technical admin can create apps.
2. In Gong, open **Admin center** > **Settings** > **API** (under Ecosystem) > **Integrations** and click **CREATE INTEGRATION**.
3. Set the redirect URI to `{{redirect_uri}}` and choose the scopes your app needs. At least: {{scopes}}
4. Save. The new row shows the **Client ID** and **Client Secret**.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. Each customer's technical admin connects once for the whole company; calls go to the API host Gong returns for that customer.
