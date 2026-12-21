---
provider_docs: https://shopify.dev/docs/apps/auth/get-access-tokens/authorization-code-grant
---

1. In your [Shopify developer dashboard](https://dev.shopify.com/), create an app.
2. Set the allowed redirection URL to `{{redirect_uri}}`.
3. Pick the access scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. Each merchant connects their own shop: your app passes the shop name (the part before `.myshopify.com`) when it starts the connect.
7. To receive webhooks, subscribe from your app to the topics you need, with the endpoint `https://<your app>/integrations/{{instance}}/webhooks`. Shopify signs them with the client secret you already set.
