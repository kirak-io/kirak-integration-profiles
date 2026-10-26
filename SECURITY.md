# Security Policy

## Reporting a security issue

If you believe a profile in this repository is unsafe, please report it to **security@kirak.io**.

**Please do not** open a public GitHub issue, discussion, or pull request for a suspected vulnerability.

Examples of what to report here:

- a profile whose `api.base_url`, `allowed_hosts` or OAuth URLs could send a user's token to a host
  the vendor does not own;
- a placeholder (`{connect.x}`, `{connection.x}`, `{settings.x}`) whose `pattern` lets a value reach
  another host;
- a webhook signature scheme that does not match the vendor's, so forged deliveries would pass;
- a `setup.md` that tells people to weaken their app's security (for example to put a secret in
  kirak.json or in client-side code).

Include the profile, what is wrong, and how it could be used, with the vendor docs that show the
correct value if you have them.

A vulnerability in the Kirak runtime itself (how it reads or enforces a profile) is covered by the
Kirak security policy: https://github.com/kirak-io/kirak/blob/main/SECURITY.md. The same address,
commitments, safe harbour and coordinated disclosure terms apply to reports about this repository.

## Our commitments to you

- We will acknowledge your report, normally **within 3 business days**.
- We will give you an initial assessment (validity and rough severity), normally **within 10 business days**.
- We will keep you updated on our progress toward a fix.
- We will credit you in the fix's pull request or release notes, if you would like to be named.

We do not offer monetary rewards at this time.

## Out of scope

- The vendors' own services and APIs: report those to the vendor.
- Applications that customers build on Kirak.
- Testing against any account, app or data that is not your own.
