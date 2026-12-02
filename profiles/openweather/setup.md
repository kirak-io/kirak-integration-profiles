---
provider_docs: https://openweathermap.org/appid
---

1. Create an account at [OpenWeather](https://home.openweathermap.org/users/sign_up) and verify your email address.
2. Open the [API keys tab](https://home.openweathermap.org/api_keys) and copy your key. A new key can take up to 2 hours to become active.
3. For One Call API 3.0, also subscribe to the **One Call API** plan; the default key does not include it.
4. Put the key in the environment as `{{env.api_key}}`, with `key_owner: app` in kirak.json.
