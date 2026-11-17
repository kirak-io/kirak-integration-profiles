---
provider_docs: https://dev.frontapp.com/docs/create-and-manage-apps
---

1. As a Front company admin, open **Settings** > **Company** > **Developers** and click **Create app**. Enter an app name and a short description, then save.
2. Open the app, go to the **Features** tab, click **Add feature**, choose **OAuth** and enable it.
3. Click **Add Redirect URL** and enter `{{redirect_uri}}`.
4. Choose the resources and permissions the app needs.
5. Copy the **Client ID** and **Client secret**.
6. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
7. For application webhooks, add the webhooks feature to the app, enter your endpoint, and put the token Front gives you in the environment as `{{env.webhook_secret}}`. Front checks the URL with an `x-front-challenge` header that your app must echo back.
