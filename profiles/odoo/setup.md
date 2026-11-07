---
provider_docs: https://www.odoo.com/documentation/19.0/developer/reference/external_api.html
---

1. Check the database runs Odoo 19.0 or later and is on a plan that includes the external API (Odoo Online: a Custom plan).
2. In Odoo, open your user menu > **Preferences** > **Account Security** and choose **New API Key**. Give it a description and a duration (at most three months), and copy the key: it is shown only once.
3. Set `{{kirak_json.settings.host}}` to the server's host name, for example `mycompany.odoo.com`, and `{{kirak_json.settings.database}}` to the database name (for Odoo Online, the instance name: `mycompany`).
4. With `key_owner: app`, put the key in the environment as `{{env.api_key}}`. With `key_owner: user`, each user creates their own key and saves it through the app.
5. Create a new key before the old one expires; an expired key answers 401 "Invalid apikey".
