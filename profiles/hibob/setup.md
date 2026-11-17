---
provider_docs: https://apidocs.hibob.com/docs/api-service-users
---

1. In Bob, open the **Service Users** page and create a service user.
2. Copy its **ID** and **Token**. The token can only be copied when it is generated; if you lose it, generate a new one.
3. Create a permission group, add the service user to it, and use **Edit permissions** to grant the people's fields and features your app reads. A new service user has no permissions.
4. Put the ID in kirak.json as `{{kirak_json.settings.service_user_id}}`, and the token in the environment as `{{env.api_key}}`. Never put the token in kirak.json.
5. For webhooks, add your endpoint in Bob's webhook configuration and copy its secret into the environment as `{{env.webhook_secret}}`. Bob sends a ping test when you save, so the endpoint must be running.
