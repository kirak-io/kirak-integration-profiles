---
provider_docs: https://www.servicenow.com/docs/r/yokohama/api-reference/rest-api-explorer/t_EnableOAuthWithREST.html
---

1. On the ServiceNow instance, as a user with the security_admin role, activate the **OAuth 2.0** plugin and set the system property `com.snc.platform.security.oauth.is.active` to `true`.
2. Go to **System OAuth** > **Application Registry**, click **New**, and choose **Create an OAuth API endpoint for external clients**.
3. Set the **Redirect URL** to `{{redirect_uri}}`, and save.
4. Copy the client_id and client_secret.
5. Put the instance name in kirak.json as `{{kirak_json.settings.instance}}` and the client_id as `{{kirak_json.client_id}}`. Put the client_secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. Users then connect their own ServiceNow accounts. For one app-level token instead, enable the client credentials grant for the application and set `"grant": "client_credentials"` on the instance; give the user the application acts as the roles it needs.
