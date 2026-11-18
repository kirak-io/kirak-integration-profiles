---
provider_docs: https://developers.smartsheet.com/api/smartsheet/guides/advanced-topics/oauth
---

1. Register as a developer at [developers.smartsheet.com](https://developers.smartsheet.com/register).
2. In Smartsheet, open the Account menu > **Developer Tools**, create a developer profile, and click **Create New App**.
3. Set the **App redirect URL** to `{{redirect_uri}}` and fill in the other fields.
4. Copy the **App client ID** and **App secret**.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. The scopes asked for: {{scopes}}
