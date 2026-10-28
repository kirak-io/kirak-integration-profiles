---
provider_docs: https://developers.strava.com/docs/authentication/
---

1. Open [Strava's API settings](https://www.strava.com/settings/api) and create an application.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. Strava calls the redirect URL the **Authorization Callback Domain**: enter only the host of `{{redirect_uri}}`.
