---
provider_docs: https://woocommerce.github.io/woocommerce-rest-api-docs/#authentication
---

1. In the store's WordPress admin, open **WooCommerce** > **Settings** > **Advanced** > **REST API** and click **Add key**.
2. Enter a description, choose a user with access to the data your app needs, and choose the permission (Read, Write or Read/Write).
3. Click **Generate API Key** and copy the Consumer key and Consumer secret. The secret is hidden once you leave the page.
4. Put the store's host in kirak.json as `{{kirak_json.settings.store_host}}` and the Consumer key as `{{kirak_json.settings.consumer_key}}`. Put the Consumer secret in the environment as `{{env.api_key}}`. Never put the secret in kirak.json.
5. For webhooks, create one under **Advanced** > **Webhooks** with your endpoint and a secret, and put the secret in the environment as `{{env.webhook_secret}}`.
6. WooCommerce stores can be on any host, so this works on paid instances only.
