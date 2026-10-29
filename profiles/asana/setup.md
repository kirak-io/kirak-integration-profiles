---
provider_docs: https://developers.asana.com/docs/oauth
---

1. Open the [Asana developer console](https://app.asana.com/0/my-apps) and create an app.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Under OAuth permission scopes, enable the scopes your app needs. At least: {{scopes}}. A scope that is not enabled there is refused at sign-in with `forbidden_scopes`.
4. Under Manage Distribution, allow the workspaces your users sign in from (any workspace, or a list). Otherwise users from another workspace see "This app is not available to your Asana workspace or organization".
5. Copy the client ID and the client secret.
6. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
