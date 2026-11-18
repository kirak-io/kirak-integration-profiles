---
provider_docs: https://docs.bigcommerce.com/docs/start/authentication/api-accounts
---

1. In the BigCommerce control panel, open **Settings** > **Store-level API accounts** and create an API account.
2. Choose the OAuth scopes your app needs. The connection check needs the store information scope (read-only is enough).
3. Copy the access token (shown once) and the store hash from the API path (`https://api.bigcommerce.com/stores/<store hash>/`).
4. Put the store hash in kirak.json as `{{kirak_json.settings.store_hash}}`, and the access token in the environment as `{{env.api_key}}`. Never put the token in kirak.json.
