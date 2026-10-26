---
provider_docs: https://developers.intercom.com/docs/build-an-integration/learn-more/authentication/setting-up-oauth
---

1. In the [Intercom Developer Hub](https://app.intercom.com/a/developer-signup), create an app.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Choose the scopes in the app's settings (they are not sent by Kirak).
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. For a workspace in the EU or Australia, set `{{kirak_json.settings.app_host}}` and `{{kirak_json.settings.api_host}}` to that region's hosts.
