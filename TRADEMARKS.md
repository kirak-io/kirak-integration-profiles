# Trademarks, Brand Assets & Intellectual Property Policy

This policy governs the use of product names, service marks, logos, and company branding within the Kirak Integration Profiles repository and on the [Kirak Integrations Directory](https://kirak.io/integrations).

---

## 1. Third-Party Trademarks & Nominative Fair Use

All product names, logos, brands, and registered trademarks referenced in this repository and on `kirak.io` belong exclusively to their respective owners.

- **Purpose of Use:** Third-party trademarks are used strictly in a **nominative fair use** capacity to identify the third-party platforms, APIs, and services with which Kirak integration profiles achieve technical interoperability.
- **No Affiliation or Endorsement:** The use of any trademark or brand name does not imply endorsement, sponsorship, certification, or affiliation with Kirak or Sizmic Limited, unless explicitly designated with an official **"Vendor"** badge indicating that the profile is maintained directly by the service provider's team.

---

## 2. Presentation in the Kirak Directory

The [Kirak Integrations Directory](https://kirak.io/integrations) presents provider listings under strict brand guidelines:

- **Directory Favicons:** By default, directory listing cards display the official website icon (favicon) published on the service provider's domain. Icons are displayed as published without alteration, recoloring, or redrawing.
- **Custom Brand SVGs (`logo.svg`):** Where a profile includes an optional `logo.svg`, it must be sourced unmodified from the vendor's official press kit or brand guidelines. The origin must be documented in `meta.json` under `logo_source`.
- **Badging & Maintenance Classification:**
  - **Vendor:** Maintained directly by the service provider's engineering team.
  - **Official:** Developed and validated by core Kirak maintainers.
  - **Community:** Authored and maintained by open-source community contributors.

---

## 3. Scope of the Open Source License

The [Apache License 2.0](LICENSE.md) applied to this repository covers the configuration manifests (`profile.json`), metadata schemas, documentation, and Python validation scripts.

> [!IMPORTANT]
> **Third-Party Brand Assets Are Not Open Source:**
> The Apache License 2.0 does **not** grant any license, title, or interest in third-party trademarks, brand names, or logos (including any `logo.svg` files). All proprietary rights remain with their respective copyright and trademark owners.

The names "Kirak", the Kirak logo, and associated brand identifiers are trademarks of Sizmic Limited. For guidelines regarding the Kirak brand, refer to the [Kirak Trademark and Brand Policy](https://kirak.io/legal/trademark).

---

## 4. Trademark Modification & Takedown Requests

If you are a trademark owner or authorized representative and wish to request the removal, replacement, or modification of a brand name or logo:

Please email: **trademark@kirak.io**

### Include the Following Details:
1. **Affected Profile:** The provider folder (e.g. `profiles/hubspot/`) or `kirak.io` listing URL.
2. **Trademark Information:** The trademarked mark, registration details (if applicable), and proof of ownership.
3. **Requested Action:** Specify whether you request:
   - Removal or replacement of a `logo.svg` file.
   - Adjustments to the provider display title or description.
   - Complete removal of the integration profile from the directory.
4. **Contact Information:** Your full name, organization, corporate email, and role.

**Our Commitment:** We aim to acknowledge and process trademark inquiries within **5 business days**. Upon agreement to remove a brand icon, we delete any `logo.svg` and set `"logo": false` in `meta.json`. The directory will then display a neutral geometric placeholder upon the next site build.

---

## 5. Copyright & DMCA Notices

If you believe that any documentation text in `setup.md`, screenshot in `images/`, or other file in this repository infringes upon your copyright, please submit a formal notice to:

**copyright@kirak.io**

Copyright notices and counter-notices are handled in accordance with the [Kirak Copyright Policy](https://kirak.io/legal/copyright).

---

## 6. Directory of Key Contacts

| Area of Inquiry | Designated Contact | Governance Policy |
|---|---|---|
| **Trademark & Brand Inquiries** | `trademark@kirak.io` | This Document |
| **Copyright & DMCA Claims** | `copyright@kirak.io` | [Kirak Copyright Policy](https://kirak.io/legal/copyright) |
| **General Legal Matters** | `legal@kirak.io` | [Kirak Legal Center](https://kirak.io/legal) |
| **Security & Vulnerabilities** | `security@kirak.io` | [Security Policy](SECURITY.md) |
| **Community Conduct & Moderation** | `conduct@kirak.io` | [Code of Conduct](CODE_OF_CONDUCT.md) |
