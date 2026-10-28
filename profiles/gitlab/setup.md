---
provider_docs: https://docs.gitlab.com/api/oauth2/
---

1. On GitLab, open **User settings** > **Applications** (or a group's **Settings** > **Applications**) and add an application, marked Confidential.
2. Set the redirect URL to `{{redirect_uri}}`.
3. Add the scopes your app needs. At least: {{scopes}}
4. Copy the client ID and the client secret.
5. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
6. For a self-managed GitLab, set `{{kirak_json.settings.host}}` to its host name.
7. For webhooks, set a long random **Secret token** on each GitLab webhook and put the same value in `{{env.webhook_secret}}`.
