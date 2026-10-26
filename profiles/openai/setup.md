---
provider_docs: https://platform.openai.com/docs/api-reference/authentication
---

1. Each user creates a key in the [OpenAI dashboard](https://platform.openai.com/api-keys).
2. Set `key_owner` to `user` in kirak.json, so each user saves their own key through your app.
3. For one key for the whole app, use `key_owner: app` and put it in the environment as `{{env.api_key}}`.
