---
provider_docs: https://developers.google.com/maps/get-started
---

1. In the Google Cloud console, pick or create a project and make sure billing is enabled for it.
2. Enable each API the app calls, such as **Places API (New)**, **Geocoding API**, **Routes API** and **Address Validation API**.
3. Go to **Google Maps Platform** > **Keys & Credentials** and choose **Create credentials** > **API key**.
4. Restrict the key to the APIs the app uses. An unrestricted key works for every Google Maps Platform service.
5. Put the key in the environment as `{{env.api_key}}`, with `key_owner: app` in kirak.json.
