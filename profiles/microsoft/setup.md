---
provider_docs: https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-auth-code-flow
---

1. In the [Microsoft Entra admin center](https://entra.microsoft.com/), open **App registrations** and choose **New registration**.
2. Pick the supported account types. They must match `{{kirak_json.settings.tenant}}`: `common` for any account, `organizations` for work and school accounts, `consumers` for personal accounts, or your tenant id for one organisation.
3. Add a redirect URI of type **Web**: `{{redirect_uri}}`.
4. Under **Certificates & secrets**, create a client secret and copy its **Value** (it is shown once).
5. Under **API permissions**, add the Microsoft Graph delegated permissions your app needs. The default scopes are: {{scopes}}
6. Copy the **Application (client) ID** from the overview page.
7. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
