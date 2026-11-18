---
provider_docs: https://docs.customer.io/accounts/settings/managing-credentials/
---

1. In Customer.io, open **Account Settings** > **API Credentials** (you need the Manage API credentials permission).
2. Click **Create API key**, choose the workspace and **Private API key**, leave **Used in** empty, and click **Create private key**.
3. Copy the key (sk_...). It is shown once.
4. Put the key in the environment as `{{env.api_key}}`. Never put it in kirak.json.
5. For an EU account, set `{{kirak_json.settings.api_host}}` to `api-eu.customer.io`.
