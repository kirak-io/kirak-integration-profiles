---
provider_docs: https://developers.freshdesk.com/api/
---

1. In Freshdesk, open your **Profile settings** and copy your **API key**.
2. Set `{{kirak_json.settings.domain}}` to your helpdesk's subdomain (the part before `.freshdesk.com`).
3. With `key_owner: app`, put the key in the environment as `{{env.api_key}}`. With `key_owner: user`, each agent saves their own key through the app.
