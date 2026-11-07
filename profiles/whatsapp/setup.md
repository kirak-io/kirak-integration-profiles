---
provider_docs: https://developers.facebook.com/docs/whatsapp/cloud-api/get-started
---

1. In [Meta for Developers](https://developers.facebook.com/apps/), create or open an app with the **WhatsApp** product added, then add a phone number under WhatsApp > API Setup.
2. Copy the **Phone number ID** shown there and set `{{kirak_json.settings.phone_number_id}}` to it (not the phone number itself).
3. In Business Settings > Users > System users, create a system user with access to this app and the WhatsApp Business Account, generate a token with the `whatsapp_business_messaging` permission, and put it in the environment as `{{env.api_key}}`. It does not expire on its own if generated as a permanent token; otherwise it lasts up to 60 days and must be regenerated and re-saved by hand before it does.
4. Under App settings > Basic, copy the **App Secret** and put it in `{{env.webhook_secret}}`.
5. Under WhatsApp > Configuration, set the webhook callback URL to `https://<your app>/integrations/{{instance}}/webhooks` and the verify token to anything (Kirak answers the verification challenge without checking it); subscribe to the `messages` field.
6. If your account serves a newer Graph API version than the default, set `{{kirak_json.settings.api_version}}`.
