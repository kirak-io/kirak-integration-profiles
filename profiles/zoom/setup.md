---
provider_docs: https://developers.zoom.us/docs/integrations/oauth/
---

1. In the [Zoom App Marketplace](https://marketplace.zoom.us/), choose **Develop** > **Build App** and create a General app with user-managed OAuth.
2. Set the OAuth Redirect URL to `{{redirect_uri}}`. Zoom refuses `http://localhost` here, so use your app's public https address (a tunnel while you develop).
3. On the **Scopes** page, add the scopes your app needs. Kirak sends none: Zoom uses the app's list, and an app with no scopes fails at sign-in with "Invalid scope". At least `user:read:user`, which the connection check (`GET /users/me`) needs; for meetings, for example `meeting:read:list_meetings`.
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. For webhooks, copy the app's Secret Token into `{{env.webhook_secret}}`.
