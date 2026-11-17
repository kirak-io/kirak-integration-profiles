---
provider_docs: https://developer.rippling.com/documentation/developer-portal/v2-guides/installation
---

1. In the Rippling developer portal, create your app listing.
2. Under **Integration** > **Scopes**, choose the scopes the app needs. At least: {{scopes}}
3. Add `{{redirect_uri}}` as a redirect URL of the listing.
4. Note the **App Authorize URL** (`https://app.rippling.com/apps/PLATFORM/APPNAME/authorize`) and put APPNAME in kirak.json as `{{kirak_json.settings.app_name}}`.
5. Under **Integration** > **Credentials**, copy the client ID and client secret. Use the production pair for customer installs; the sandbox pair is for testing only.
6. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
7. After a customer connects, call `mark_app_installed` once to finish the install in Rippling.
