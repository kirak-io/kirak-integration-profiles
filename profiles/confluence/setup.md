---
provider_docs: https://developer.atlassian.com/cloud/confluence/oauth-2-3lo-apps/
---

1. Open the [Atlassian developer console](https://developer.atlassian.com/console/myapps/) and choose **Create** > **OAuth 2.0 integration**.
2. Under **Permissions**, add the **Confluence API** and the scopes your app needs. At least: {{scopes}}
3. Under **Authorization**, choose **OAuth 2.0 (3LO)** and set the callback URL to `{{redirect_uri}}`.
4. Under **Settings**, copy the client ID and the secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
