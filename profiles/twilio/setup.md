---
provider_docs: https://www.twilio.com/docs/usage/requests-to-twilio
---

1. In the [Twilio Console](https://console.twilio.com/), copy the **Account SID** and the **Auth Token**.
2. Set `{{kirak_json.settings.account_sid}}` to the Account SID.
3. With `key_owner: app`, put the Auth Token in the environment as `{{env.api_key}}`.
4. For webhooks, set your app's webhook URL (`https://<your app>/integrations/<instance>/webhooks`) as the status callback, and put the Auth Token in `{{env.webhook_secret}}` as well.
