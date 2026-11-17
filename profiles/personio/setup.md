---
provider_docs: https://developer.personio.de/docs/getting-started-with-the-personio-api
---

1. In Personio, open **Marketplace** > **Connected integrations** and click **Create custom integration**. Your user needs API access rights.
2. Give the integration the scopes your app needs. At least: {{scopes}}
3. Copy the client_id and client_secret from the API credentials.
4. Put the client_id in kirak.json as `{{kirak_json.client_id}}` and set `"grant": "client_credentials"` on the instance. Put the client_secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
5. Optionally add an `X-Personio-App-ID` header (an UPPER_SNAKE_CASE name for your app) to the instance's headers; Personio strongly recommends it.
