---
provider_docs: https://developer.todoist.com/guides
---

1. In the Todoist App Management Console, create an app and add the redirect URL `{{redirect_uri}}`.
2. Choose the scopes your app needs. At least: {{scopes}}
3. Copy the client ID and the client secret.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
