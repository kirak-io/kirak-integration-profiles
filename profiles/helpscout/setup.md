---
provider_docs: https://developer.helpscout.com/mailbox-api/overview/authentication/
---

1. In Help Scout, open **Your Profile** > **My apps** and click **Create My App**.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Copy the App ID and App Secret.
4. Put the App ID in kirak.json as `{{kirak_json.client_id}}`, and the App Secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
5. To use the app with your own Help Scout account only, set `"grant": "client_credentials"` on the instance; no user needs to connect.
6. For webhooks, open **Settings** > **Workspace** > **Apps** > **Webhooks**, enter your endpoint and a random secret of 40 characters or less, and put the same secret in the environment as `{{env.webhook_secret}}`.
