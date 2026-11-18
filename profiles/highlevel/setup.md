---
provider_docs: https://help.gohighlevel.com/support/solutions/articles/155000003054-private-integrations-everything-you-need-to-know
---

1. In HighLevel, at the agency or sub-account level your app needs, open **Settings** > **Private Integrations** and click **Create New Integration**.
2. Enter a name and description, and select the scopes and permissions your app needs.
3. Generate the Private Integration Token and copy it. It may be shown only once.
4. Put the token in the environment as `{{env.api_key}}`. Never put it in kirak.json.
5. To rotate it, choose **Rotate and expire this token later**: the old token keeps working for seven days while you update the environment.
