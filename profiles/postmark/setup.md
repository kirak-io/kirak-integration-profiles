---
provider_docs: https://postmarkapp.com/developer/api/messages-api
---

1. In Postmark, open the server you want to use, then its **API Tokens** tab, and copy the server API token.
2. Put the token in the environment as `{{env.api_key}}`. Never put it in kirak.json.
3. To receive webhooks, pick a user name and a password, and set the webhook URL (the stream's **Webhooks**, or the server's inbound webhook URL) to `https://user:password@<your app>/integrations/{{instance}}/webhooks`.
4. Base64-encode `user:password` (for example `printf 'user:password' | base64`) and put the result in the environment as `{{env.webhook_secret}}`. Postmark sends it as `Authorization: Basic <that value>`.
