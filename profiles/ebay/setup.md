---
provider_docs: https://developer.ebay.com/develop/guides/sell/authorization
---

1. In the [eBay Developers Program](https://developer.ebay.com/my/keys), create a Production keyset under **Application Keys**.
2. Next to the Production App ID, choose **User Tokens**, then **Get a Token from eBay via Your Application** and add an RuName (eBay Redirect URL name). Fill in the display title and privacy policy URL, and set **Auth Accepted URL** to `{{redirect_uri}}`.
3. Copy the RuName and set it as `{{kirak_json.settings.runame}}`. eBay takes this name, not the URL, as the redirect_uri.
4. Check the scopes your keyset has (Application Keys > OAuth Scopes). At least: {{scopes}}
5. Put the App ID (client ID) in kirak.json as `{{kirak_json.client_id}}`, and the Cert ID (client secret) in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
