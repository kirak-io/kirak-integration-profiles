---
provider_docs: https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_157771733782.html
---

1. In the NetSuite account, enable the **OAuth 2.0** feature, set up roles with OAuth 2.0 permissions, and assign the users who will connect to those roles.
2. As an administrator, go to **Setup** > **Integration** > **Manage Integrations** > **New**. Enter a name and set **State** to Enabled.
3. On the **Authentication** subtab, under OAuth 2.0, check **Authorization Code Grant** and **REST Web Services** (plus RESTlets or SuiteAnalytics Connect if your app needs them). Leave **Public Client** unchecked.
4. Set **Redirect URI** to `{{redirect_uri}}`. NetSuite takes https only.
5. Save. The client ID and client secret are shown only this first time.
6. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
7. The scopes asked for are: {{scopes}}
