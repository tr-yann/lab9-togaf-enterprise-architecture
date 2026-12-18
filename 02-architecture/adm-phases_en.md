[Lire en Français](adm-phases_fr.md) | English Version

# TOGAF ADM Phases: A Security Perspective

The TOGAF Architecture Development Method (ADM) provides a step-by-step approach to enterprise architecture. Here is how security is integrated into each phase.

## Preliminary Phase: Security Frameworks
- **Action:** Define the security frameworks to be used (ISO 27001, NIST CSF 2.0).
- **Artifact:** Security Architecture Principles (e.g., "Zero Trust", "Privacy by Design").

## Phase A: Architecture Vision
- **Action:** The CISO and Enterprise Architect define the high-level security goals for the initiative.
- **Security Input:** What is the risk appetite for this project? Are we handling PII or critical financial data?

## Phase B: Business Architecture
- **Action:** Map the business capabilities.
- **Security Input:** Identify which business functions require the highest level of protection (e.g., Payment processing requires higher security than the cafeteria menu).

## Phase C: Information Systems Architecture (Data & Application)
- **Action:** Design the data and application layers.
- **Security Input:** Data Classification (Public, Internal, Confidential, Restricted). Application Security requirements (SAST/DAST, API security).

## Phase D: Technology Architecture
- **Action:** Design the infrastructure (Cloud, Network).
- **Security Input:** Define the Security Reference Architecture (SRA). How are firewalls, IAM, and encryption deployed? What are the cloud guardrails?

## Phase E & F: Opportunities, Solutions, and Migration Planning
- **Action:** Plan how to transition from the baseline to the target architecture.
- **Security Input:** Ensure security controls are not bypassed during the migration. Define a Vulnerability Management plan for the transition period.

## Phase G & H: Implementation Governance and Architecture Change Management
- **Action:** Oversee the build and monitor for changes.
- **Security Input:** The Architecture Review Board (ARB) conducts security compliance reviews. Any deviation from the SRA must be documented, assigned an accountable owner and handled through the organisation's risk-acceptance process.
