---
provider_docs: https://posthog.com/docs/api
---

1. In PostHog, open **Settings** > **Personal API keys** and create a key with the scopes your app needs.
2. Set `{{kirak_json.settings.host}}` to `eu.posthog.com` for an EU Cloud project.
3. With `key_owner: app`, put the key in the environment as `{{env.api_key}}`. With `key_owner: user`, each user saves their own key through the app.
