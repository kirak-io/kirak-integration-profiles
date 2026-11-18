---
provider_docs: https://developer.close.com/integrations/create-an-oauth-app
---

1. In Close, open **Settings** > **Developer** > **OAuth Apps** and click **Create App**.
2. Enter the **App Name** and **App Description**, and set the **Redirect URL** to `{{redirect_uri}}` (https only).
3. Click **Create** and copy the **Client ID** and **Client Secret**.
4. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
5. New apps are private: only your own organization can authorize them until Close publishes the app.
