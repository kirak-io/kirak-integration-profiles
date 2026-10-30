---
provider_docs: https://resend.com/docs/api-reference/introduction
---

1. In Resend, open **API Keys** and create a key. Full access lets the connection check list your domains; a sending-only key can only send.
2. With `key_owner: app`, put the key in the environment as `{{env.api_key}}`. With `key_owner: user`, each user saves their own key through the app.
3. For webhooks, open **Webhooks**, add your app's webhook URL (`https://<your app>/integrations/resend/webhooks`), choose the events, and copy the signing secret (`whsec_...`) into `{{env.webhook_secret}}`.
