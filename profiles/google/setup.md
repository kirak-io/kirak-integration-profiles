---
provider_docs: https://developers.google.com/identity/protocols/oauth2/web-server
---

1. In the [Google Cloud console](https://console.cloud.google.com/), pick or create a project.
2. Under **APIs & Services** > **Library**, enable each API your app calls (Gmail, Drive, Calendar, Sheets, ...).
3. Configure the OAuth consent screen: app name, support email, and the scopes your app asks for. The default scopes are: {{scopes}}
4. Under **Credentials**, choose **Create credentials** > **OAuth client ID** > **Web application**, and add `{{redirect_uri}}` under **Authorized redirect URIs**.
5. Copy the client ID and the client secret.
6. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
7. Sensitive and restricted scopes (Gmail, most of Drive) need Google's app verification before people outside your test users can connect.
