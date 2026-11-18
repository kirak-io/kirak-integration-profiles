---
provider_docs: https://docs.mixpanel.com/reference/service-accounts
---

1. In Mixpanel, open **Organization settings** > **Service Accounts** (Owner or Admin) and create a service account with the role and projects your app needs.
2. Copy the username and secret. The secret cannot be seen again.
3. Put the username in kirak.json as `{{kirak_json.settings.service_account_username}}`, and the secret in the environment as `{{env.api_key}}`. Never put the secret in kirak.json.
4. For an EU or India project, set `{{kirak_json.settings.api_host}}` to `eu.mixpanel.com` or `in.mixpanel.com`.
