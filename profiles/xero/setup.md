---
provider_docs: https://developer.xero.com/documentation/guides/oauth2/auth-flow
---

1. Open [My Apps](https://developer.xero.com/app/manage) on the Xero developer site and choose **New app**, of type **Web app**.
2. Set the redirect URI to `{{redirect_uri}}`.
3. Copy the client ID, then generate a client secret and copy it.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
5. The default scopes are: {{scopes}}. An app that is not a Xero partner is limited to 25 connected organisations.
