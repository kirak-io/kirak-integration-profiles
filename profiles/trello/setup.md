---
provider_docs: https://developer.atlassian.com/cloud/trello/guides/rest-api/authorization/
---

1. Open the [Power-Up admin portal](https://trello.com/apps/admin), create or open your Power-Up, and go to the **Trello Auth** tab.
2. Click **Generate a new API Key**. Put the API key in kirak.json as `{{kirak_json.settings.api_key}}`; Trello treats it as public.
3. Get a token for the Trello user: open `https://trello.com/1/authorize?key=<API key>&scope=read,write&expiration=never&response_type=token` while signed in as that user and approve. Put the token in the environment as `{{env.api_key}}`. Never put it in kirak.json.
4. For webhooks, copy the application secret from the same Trello Auth tab into the environment as `{{env.webhook_secret}}`, and register each webhook with your app's exact public webhook URL as `callbackURL`.
