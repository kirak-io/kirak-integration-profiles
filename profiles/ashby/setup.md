---
provider_docs: https://developers.ashbyhq.com/docs/authentication
---

1. In Ashby, open the API keys page (**Admin** > **API Keys**) and create a key.
2. Give the key the permissions your app needs, such as candidates read. The connection check calls `apiKey.info`, which needs the API keys read permission.
3. Put the key in the environment as `{{env.api_key}}`. Never put it in kirak.json.
4. For webhooks, open **Admin** > **Integrations** > **Webhooks**, click **New**, enter your endpoint URL and a **Secret Token**. Put the same token in the environment as `{{env.webhook_secret}}`. Ashby sends a ping when you save, so the endpoint must be running.
