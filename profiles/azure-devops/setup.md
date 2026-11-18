---
provider_docs: https://learn.microsoft.com/en-us/azure/devops/integrate/get-started/authentication/entra-oauth
---

1. In the Microsoft Entra admin center, register an app and add a **Web** redirect URI: `{{redirect_uri}}`.
2. Under **API permissions**, add a permission and select **Azure DevOps** from the list of resources.
3. Under **Certificates & secrets**, create a client secret and copy its **Value** (shown once).
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
5. Set `{{kirak_json.settings.organization}}` to the Azure DevOps organization.
