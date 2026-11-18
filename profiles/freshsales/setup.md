---
provider_docs: https://developers.freshworks.com/crm/api/
---

1. In Freshsales, click your profile picture and select **Profile Settings**, then open the **API Settings** tab.
2. Copy the key in **Your API key**, and the **Bundle alias** shown below it.
3. Put the bundle alias in kirak.json as `{{kirak_json.settings.bundle_alias}}`, and the API key in the environment as `{{env.api_key}}`. Never put the key in kirak.json.
4. The key acts as its user: calls see only the data that user can access.
