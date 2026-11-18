---
provider_docs: https://docs.developers.clio.com/api-docs/clio-manage/applications/
---

1. In the [Clio Developer Portal](https://developers.clio.com/apps), create an application with a name, description and website.
2. Add `{{redirect_uri}}` to its Redirect URIs and choose the App Permissions your app needs.
3. Copy the application's key and secret.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
