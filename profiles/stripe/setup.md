---
provider_docs: https://docs.stripe.com/keys
---

1. In the Stripe Dashboard, open **Developers > API keys** and copy a secret key. Use a test key (`sk_test_...`) while you build.
2. Put the key in the environment as `{{env.api_key}}`. Never put it in kirak.json.
3. For webhooks, open **Developers > Webhooks**, add an endpoint at `https://<your app>/integrations/stripe/webhooks`, choose the events, and copy its signing secret (`whsec_...`) into `{{env.webhook_secret}}`.
