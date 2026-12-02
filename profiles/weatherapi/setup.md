---
provider_docs: https://www.weatherapi.com/docs/authentication/
---

1. [Sign up](https://www.weatherapi.com/signup) for a WeatherAPI.com account. The free plan includes 100,000 calls a month.
2. Open [your account](https://www.weatherapi.com/my/) and copy your API key. Use **Regenerate** next to it if the key is ever exposed.
3. Put the key in the environment as `{{env.api_key}}`, with `key_owner: app` in kirak.json.
