---
provider_docs: https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/devenv-develop-connect-apps
---

1. In the Azure portal, open **App registrations** and register an app. Choose multitenant if customers in other tenants will connect.
2. Add a **Web** redirect URI: `{{redirect_uri}}`.
3. Under **API permissions** > **Add a permission** > **Microsoft APIs**, choose **Dynamics 365 Business Central** > **Delegated permissions** > **Financials.ReadWrite.All**, then **Add permissions**.
4. Under **Certificates & secrets**, click **New client secret** and copy its **Value** (shown once).
5. Put the application (client) ID in kirak.json as `{{kirak_json.client_id}}`, and the secret value in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. Set the environment name in kirak.json as `{{kirak_json.settings.environment}}` (default `production`).
7. Users who connect need a Business Central license. After connecting, calls go to the user's first company; switch companies on the connection.
