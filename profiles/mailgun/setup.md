---
provider_docs: https://documentation.mailgun.com/docs/mailgun/api-reference/
---

1. In Mailgun, open **API Security** and create or copy an API key.
2. For an EU-region account, set `{{kirak_json.settings.host}}` to `api.eu.mailgun.net`.
3. With `key_owner: app`, put the key in the environment as `{{env.api_key}}`.
