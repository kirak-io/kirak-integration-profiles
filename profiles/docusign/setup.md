---
provider_docs: https://developers.docusign.com/platform/auth/authcode/authcode-get-token/
---

1. In Docusign's developer **Apps and Keys** page, add an app, choose **Authorization Code Grant**, and add a secret key.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. For production, set `{{kirak_json.settings.auth_host}}` to `account.docusign.com` after Docusign approves the app.
