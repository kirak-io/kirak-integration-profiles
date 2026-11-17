---
provider_docs: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/walkthrough-register-app-azure-active-directory
---

1. In the Microsoft Entra admin center, open **App registrations** > **New registration**. For supported account types choose accounts in any organizational directory (multitenant) or only your own.
2. Add a **Web** redirect URI: `{{redirect_uri}}`.
3. Under **API permissions**, add the **Dataverse** API's delegated permission **user_impersonation** (Access Dynamics 365 as organization users). Grant admin consent for your tenant; a customer's admin consents for theirs.
4. Under **Certificates & secrets**, create a new client secret and copy its **Value** (shown once).
5. Put the application (client) ID in kirak.json as `{{kirak_json.client_id}}`, and the secret value in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. In Power Apps, open **Settings** > **Developer resources** and copy the environment's **Web API endpoint**. Put its host in kirak.json as `{{kirak_json.settings.environment_host}}`.
7. The scope asked for names that host: {{scopes}}
