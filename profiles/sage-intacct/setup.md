---
provider_docs: https://developer.sage.com/intacct/docs/1/sage-intacct-rest-api/get-started/quick-start
---

1. Get a Sage Intacct web services license (a sender ID and sender password) from your Sage Intacct account manager or partner representative.
2. Sign in to the [Sage Developer Console](https://developer.sage.com/console/organisations). Under **Applications** > **New Application**, select **Sage Intacct**, then **Enrol** in the Sage Intacct Developer Programme with your sender ID.
3. Select **Applications** > **New Application** > **Sage Intacct** again and enter an **Application name**.
4. Under **Redirect URIs**, enter `{{redirect_uri}}`.
5. Enter the **Intacct Web Services License Password** and choose the **Client Scope**: Production or Non-production. It cannot be changed later.
6. Select **Create Application** and wait for Sage's approval email. Then copy the client ID and client secret.
7. Put the client ID in kirak.json as `{{kirak_json.client_id}}`, and the client secret in the environment as `{{env.client_secret}}`. Never put the secret in kirak.json.
8. Each customer company must authorize your sender ID on its Company Security tab, or an admin user approves the connection.
