---
provider_docs: https://developers.facebook.com/docs/development/create-an-app
---

1. Create an app at [Meta for Developers](https://developers.facebook.com/apps/creation/) and add Facebook Login.
2. Under **Facebook Login** > **Settings** > **Client OAuth Settings**, add `{{redirect_uri}}` to the Valid OAuth Redirect URIs.
3. Request the permissions your app needs. At least: {{scopes}} Permissions for other people's data need App Review and Business Verification.
4. In **App settings** > **Basic**, copy the App ID and App secret.
5. Put the App ID in kirak.json as `{{kirak_json.client_id}}`, and the App secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json. The App secret also checks webhook signatures.
