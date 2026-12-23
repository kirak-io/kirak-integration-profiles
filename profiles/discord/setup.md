---
provider_docs: https://docs.discord.com/developers/reference#authentication
---

1. In the [Discord Developer Portal](https://discord.com/developers/applications), create an application.
2. Under **Bot**, click **Reset Token** and copy the bot token.
3. Under **OAuth2** > **URL Generator**, tick the `bot` scope and the permissions the app needs, such as **View Channels** and **Send Messages**. Open the URL it gives and add the bot to your server.
4. Put the bot token in the environment as `{{env.api_key}}`. Never put it in kirak.json.
5. To get a channel's id, turn on **Developer Mode** in Discord's settings (**Advanced**), then right-click the channel and choose **Copy Channel ID**.
