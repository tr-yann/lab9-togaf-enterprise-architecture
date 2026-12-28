[Lire en Français](business-capability-map_fr.md) | English Version

# Business Capability Map & Security Overlay

## 1. The Business Capabilities
The bank operates on five core business capabilities:
1. **Customer Onboarding (KYC)**
2. **Payment Processing (Transactions)**
3. **Investment Management (Portfolios)**
4. **Customer Support (Helpdesk)**
5. **Corporate HR & Finance (Internal)**

## 2. The Security Overlay
Not all capabilities require the same level of security. We apply the "CIA Triad" based on the business impact:

| Business Capability | Confidentiality | Integrity | Availability | Security Tier |
| :--- | :--- | :--- | :--- | :--- |
| Customer Onboarding | High (PII/Financial) | High (Fraud risk) | Medium | **Tier 1** |
| Payment Processing | High | Critical (Financial) | Critical (Downtime = lost revenue) | **Tier 1** |
| Investment Management | High | High | Medium | **Tier 2** |
| Customer Support | Medium | Low | High | **Tier 2** |
| Corporate HR & Finance | Medium | Medium | Low | **Tier 3** |

## 3. Security Controls per Tier

### Tier 1 (Critical)
- **Identity:** Strict MFA, PAM (Privileged Access Management) for all admins.
- **Data:** End-to-end encryption (TLS 1.3, AES-256 at rest), Tokenization.
- **Monitoring:** 24/7 SOC monitoring, SIEM alerts on any anomaly.
- **Architecture:** Zero Trust Network Access (ZTNA). No direct internet exposure.

### Tier 2 (Standard)
- **Identity:** Standard MFA for remote access.
- **Data:** Encryption at rest.
- **Monitoring:** SIEM alerts during business hours.
- **Architecture:** Web Application Firewall (WAF) protection.

### Tier 3 (Internal)
- **Identity:** Standard corporate credentials.
- **Data:** Standard backup.
- **Monitoring:** Standard endpoint protection (EDR).
- **Architecture:** Network segmentation.

## Interpretation and tailoring note

The CIA ratings and tiers are illustrative, not inherent properties of a department or process. Assess each capability using business impact analysis, data classification, legal obligations, dependencies, recovery objectives and threat context. HR and Finance data may require high confidentiality and integrity even where availability requirements are moderate. Controls such as 24/7 SOC, TLS 1.3, AES-256 and ZTNA are design options to validate against the actual architecture, supplier support and risk; they are not universal compliance requirements.
