<!--
DRAFT -- pending legal review, together with the kirak.io legal pages (kirak-website/legal/).
Contacts are taken from those drafts: trademark@ (05-trademark-and-brand-policy.md),
copyright@ and legal@ (15-copyright-dmca-policy.md). The response times are to confirm.
-->

# Trademarks, logos and takedown requests

## Third-party names and logos

Product names, logos and brands shown in this repository and in the Kirak integrations directory
(https://kirak.io/integrations) are trademarks of their respective owners. They are used only to
identify the service a profile connects to. Their use does not imply that the owner endorses,
sponsors or is affiliated with Kirak or Sizmic Limited, unless a profile is marked as maintained by
the vendor.

How the directory shows them:

- The icon on each card is the service's own website icon (favicon), fetched when kirak.io is built
  and served from kirak.io. It is shown as published: not recoloured, cropped or redrawn.
- A profile folder may hold a `logo.svg` instead. It must come unmodified from the vendor's brand
  page or press kit, and that source is recorded in the profile's `meta.json` (`logo_source`).
- A "Vendor" badge is shown only when the service's own team maintains the profile. Every other
  profile is labelled "Official" (maintained by Kirak) or "Community".

The Apache License 2.0 in [LICENSE.md](LICENSE.md) covers the profiles, documentation and scripts in
this repository. It does **not** cover third-party names or logos, including any `logo.svg` file:
those remain the property of their owners, and no licence to them is granted.

The Kirak name and logo are trademarks of Sizmic Limited; see the Kirak Trademark and Brand Policy
at https://kirak.io/legal/trademark.

## Asking us to remove a name or logo

If you own a trademark shown here and want its logo removed, or believe the way we use it is
misleading, email **trademark@kirak.io** with:

- the profile (for example `profiles/hubspot/`) or the kirak.io page;
- the mark, and who owns it;
- what you want changed (remove the icon, change the description, remove the listing);
- your name, organisation and a way to reach you.

We aim to reply within 5 business days. When we agree to remove an icon, we delete any `logo.svg`
and set `"logo": false` in the profile's `meta.json`. The directory then shows a plain initial in
place of the icon from the next site build.

## Copyright notices

For a claim that content in this repository (text in a `setup.md`, a screenshot in `images/`, a
logo file) copies your work without permission, email **copyright@kirak.io**. Notices and
counter-notices follow the Kirak Copyright Policy at https://kirak.io/legal/copyright.

## Other matters

- Other intellectual property questions: **legal@kirak.io**
- A security issue in a profile (for example a host that could leak a token): **security@kirak.io**,
  not a public issue; see [SECURITY.md](SECURITY.md)
- Conduct in this repository's issues and pull requests: **conduct@kirak.io**; see
  [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
