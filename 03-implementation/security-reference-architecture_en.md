[🇫🇷 Lire en Français](security-reference-architecture_fr.md) | 🇬🇧 English Version

# Security Reference Architecture (SRA)

## 1. Purpose
The SRA defines the standard building blocks for security across the enterprise. It prevents every project from reinventing the wheel. If a business unit wants a new application, they must use these standard patterns.

## 2. Core Building Blocks

### Identity and Access Management (IAM)
- **Standard:** All employees must use Single Sign-On (SSO) via Azure AD.
- **Access Control:** Role-Based Access Control (RBAC) is mandatory. 
- **Privileged Access:** Domain Admin accounts are strictly prohibited for daily use. All admin access must go through a PAM (Privileged Access Management) vault.

### Data Protection
- **At Rest:** All databases and storage buckets must be encrypted using AES-256.
- **In Transit:** TLS 1.3 is the minimum standard. TLS 1.0 and 1.1 are blocked at the network edge.
- **Classification:** Data must be tagged at creation (Public, Internal, Confidential, Restricted).

### Network Security
- **Zero Trust:** The internal network is assumed hostile. Micro-segmentation is applied to the datacenter.
- **Remote Access:** VPN access is restricted. Standard remote access is via ZTNA (Zero Trust Network Access) with device posture checks.

### Monitoring and Logging
- **Centralization:** All logs (firewall, application, OS) must be forwarded to the central SIEM.
- **Retention:** 90 days hot storage, 1 year cold storage (DORA compliance).

## 3. The "Deploy in 48 Hours" Pattern
To solve the business frustration of slow security reviews, we define a standard SaaS procurement pattern:
1. Business requests a standard tool (e.g., a new project management app).
2. IT verifies if it supports SAML for SSO.
3. IT verifies if the vendor signs our standard Data Processing Agreement (DPA).
4. If yes, the tool is approved automatically in 48 hours without a full architecture review.
