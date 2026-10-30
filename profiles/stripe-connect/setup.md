---
provider_docs: https://docs.stripe.com/connect/oauth-reference
---

1. In the Stripe Dashboard, open **Settings > Connect > Onboarding options > OAuth** and add the redirect URL `{{redirect_uri}}`.
2. Copy your platform's client ID (`ca_...`) and put it in kirak.json as `{{kirak_json.client_id}}`.
3. Copy your platform's secret key and put it in the environment as `{{env.client_secret}}`. Use a test key (`sk_test_...`) while you build. Never put it in kirak.json.
