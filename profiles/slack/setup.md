---
provider_docs: https://docs.slack.dev/authentication/installing-with-oauth
---

1. Open [Slack's app page](https://api.slack.com/apps) and choose **Create New App** > **From scratch**.
2. Under **OAuth & Permissions**, add `{{redirect_uri}}` as a redirect URL.
3. Under **User Token Scopes** (not bot scopes), add the scopes your app needs. At least: {{scopes}}
4. Under **Basic Information** > **App Credentials**, copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
