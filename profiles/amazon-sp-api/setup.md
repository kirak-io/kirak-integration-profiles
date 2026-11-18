---
provider_docs: https://developer-docs.amazon.com/sp-api/docs/website-authorization-workflow
---

1. In [Solution Provider Portal](https://solutionproviderportal.amazon.com), register a public seller application with the roles your app needs.
2. In the app's OAuth settings, set the **OAuth Login URI** to `{{redirect_uri}}/login` and the **OAuth Redirect URI** to `{{redirect_uri}}`.
3. Copy the application id and set it as `{{kirak_json.settings.application_id}}`.
4. Set `{{kirak_json.settings.seller_central_host}}` and `{{kirak_json.settings.api_host}}` for your sellers' Amazon store (sellercentral.amazon.com and sellingpartnerapi-na.amazon.com for the US), and `{{kirak_json.settings.user_agent}}` to your app's name, version and language, such as `My Selling Tool/2.0 (Language=Python)`.
5. Under **LWA credentials**, view the client identifier and client secret. Put the client identifier in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. To test a Draft app, add `"authorize_params": {"version": "beta"}` to the instance in kirak.json; remove it once the app is listed.
