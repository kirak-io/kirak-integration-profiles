---
provider_docs: https://docs.segmentapis.com/tag/Getting-Started
---

1. In Segment, choose the workspace, open **Settings** > **Access Management** > **Tokens**, and click **+Create Token**.
2. Choose a **Public API token** (not a Config API token) and copy it.
3. Put the token in the environment as `{{env.api_key}}`. Never put it in kirak.json.
4. For an EU workspace, set `{{kirak_json.settings.api_host}}` to `eu1.api.segmentapis.com`.
