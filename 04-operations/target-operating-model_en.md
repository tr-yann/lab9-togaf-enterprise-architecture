[🇫🇷 Lire en Français](target-operating-model_fr.md) | 🇬🇧 English Version

# Target Operating Model (TOM) for Security

## 1. The Current Problem
Security is currently a centralized team of 5 people at headquarters. They try to review every project, which creates a bottleneck. The business units (e.g., the London branch) have started hiring their own IT security staff to bypass headquarters.

## 2. The Future State: "Hub and Spoke" Model
We are shifting to a Federated model, managed by a central Hub.

### The Central Hub (Headquarters)
- **Roles:** CISO, Security Architects, GRC Analysts.
- **Responsibilities:** Define the Security Reference Architecture (SRA), manage enterprise risk, run the SOC, and handle regulatory reporting (DORA/NIS2).

### The Spokes (Business Units / Geographies)
- **Roles:** Local Security Officers (LSO).
- **Responsibilities:** Apply the SRA locally, manage local compliance (e.g., local data protection laws), and act as the first point of contact for local business needs.

## 3. The RACI Matrix
To eliminate the "unclear roles" problem identified in the audit:

| Activity | Central CISO | Local Security Officer | IT Operations |
| :--- | :--- | :--- | :--- |
| Define Security Policy | **A** (Accountable) | C (Consulted) | I (Informed) |
| put in place Security Controls | I | **A** | R (Responsible) |
| Incident Response (Major) | **A** / R | C | R |
| Approve New SaaS Tool | I | **A** (if within SRA) | R |

*(A = Accountable, R = Responsible, C = Consulted, I = Informed)*
