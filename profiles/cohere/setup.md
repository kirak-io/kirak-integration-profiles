---
provider_docs: https://docs.cohere.com/reference/about
---

1. Each user creates a key on the [Cohere API keys page](https://dashboard.cohere.com/api-keys). A trial key is free and rate limited; a production key needs billing set up.
2. Set `key_owner` to `user` in kirak.json, so each user saves their own key through your app.
3. For one key for the whole app, use `key_owner: app` and put it in the environment as `{{env.api_key}}`.
