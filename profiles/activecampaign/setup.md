---
provider_docs: https://developers.activecampaign.com/reference/authentication
---

1. In ActiveCampaign, open **Settings** and the **Developer** tab.
2. Copy the API URL and the API key.
3. Put the API URL's host (such as `youraccountname.api-us1.com`) in kirak.json as `{{kirak_json.settings.api_host}}`, and the API key in the environment as `{{env.api_key}}`. Never put the key in kirak.json.
4. The key acts as its user; each user has their own.
