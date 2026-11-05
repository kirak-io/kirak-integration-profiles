# Security Policy

The Kirak team takes the security of our integration catalog seriously. This policy outlines how to report suspected security vulnerabilities in the profiles, schemas, and verification tooling hosted in this repository.

---

## Reporting a Vulnerability

If you discover or suspect a security vulnerability in any integration profile or repository script, please report it privately to:

**security@kirak.io**

> [!CAUTION]
> **Do not open public GitHub issues, discussions, or pull requests for suspected security vulnerabilities.** All disclosures must be coordinated privately to protect users of the Kirak runtime.

### Information to Include in Your Report
To help us triage and resolve the issue quickly, please provide:
1. **Target Profile:** The affected provider directory (e.g., `profiles/<name>/`).
2. **Vulnerability Type:** A detailed description of the flaw and its potential impact.
3. **Proof of Concept (PoC):** Step-by-step instructions or sample configuration demonstrating how the flaw could be exploited.
4. **Vendor Documentation:** Citations or links to official vendor documentation verifying the intended security behavior.
5. **Remediation Suggestion:** *(Optional)* Recommended patch or regex adjustment.

---

## Examples of Profile Vulnerabilities to Report

Because integration profiles declare security boundaries for the Kirak runtime, vulnerabilities typically involve:

- **Host Injection & Token Exfiltration:**
  An `api.base_url`, `api.allowed_hosts`, `token_url`, or `refresh_url` that could cause the Kirak proxy to transmit user bearer credentials to an endpoint not owned or operated by the vendor.
- **Server-Side Request Forgery (SSRF) via Placeholders:**
  A regex `pattern` on a `{settings.x}`, `{connect.x}`, or `{connection.x}` placeholder that is too loose (e.g. permitting unescaped dots, arbitrary subdomains, or external host injection).
- **Cryptographic Webhook Forgery:**
  A `webhooks.signature` recipe that misconfigures the HMAC algorithm, signed string template, or timestamp tolerance window, enabling unauthenticated or replayed deliveries to pass verification.
- **Insecure Developer Guidance:**
  Instructions in a `setup.md` guide that advise developers to weaken application security (e.g., placing secrets in client-side code, using insecure redirect URIs, or disabling PKCE unnecessarily).

---

## Vulnerabilities in the Kirak Runtime

Vulnerabilities within the core Kirak runtime engine (how Kirak enforces profiles, encrypts tokens in the database, or proxies requests) are governed by the primary Kirak Security Policy:
[https://github.com/kirak-io/kirak/blob/main/SECURITY.md](https://github.com/kirak-io/kirak/blob/main/SECURITY.md).

The same security commitments, disclosure timelines, and safe harbor terms apply across all Kirak repositories.

---

## Our Commitments & Response Timeline

When you report a vulnerability in good faith, we commit to the following:

| Milestone | Expected Response Window |
|---|---|
| **Acknowledgment** | Within **3 business days** of receipt. |
| **Initial Assessment** | Within **10 business days**, confirming validity and provisional severity. |
| **Progress Updates** | Regular status updates as a fix is developed and verified. |
| **Public Credit** | Public recognition in the release notes and advisory (if desired). |

*Note: Kirak does not operate a paid bug bounty program at this time.*

---

## Safe Harbor

Kirak considers security research conducted under this policy to be authorized. If you make a good-faith effort to comply with this policy during your research:
- We will not pursue civil or criminal action against you for accidental, good-faith violations.
- We will work with you to understand and resolve the issue quickly.
- We request that you give us a reasonable amount of time to remediate the vulnerability before publicly disclosing it.

---

## Out of Scope

The following areas are strictly out of scope:
- Vulnerabilities within the third-party vendors' own cloud infrastructure, APIs, or developer portals (please report these directly to the respective vendor).
- Custom applications developed by end-users or organizations using Kirak.
- Testing, accessing, or degrading accounts, applications, or data that you do not personally own or have explicit authorization to test.
- Denial of Service (DoS/DDoS) attacks against Kirak services or third-party vendor APIs.
