---
provider_docs: https://amplitude.com/docs/apis/authentication
---

1. In Amplitude, open **Settings** > **Projects** and select the project.
2. On the **General** tab, select **Manage** next to API Key and Secret Key and copy both. The secret key is shown only when generated.
3. Put the API Key in kirak.json as `{{kirak_json.settings.project_api_key}}`, and the Secret Key in the environment as `{{env.api_key}}`. Never put the secret key in kirak.json.
4. For an EU project, set `{{kirak_json.settings.api_host}}` to `analytics.eu.amplitude.com`.
