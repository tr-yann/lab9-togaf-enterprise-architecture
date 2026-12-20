[Lire en Français](architecture-board-charter_fr.md) | English Version

# Architecture Review Board (ARB) Charter

## 1. Purpose
The Architecture Review Board (ARB) exists to ensure that all technology projects align with the enterprise Security Reference Architecture (SRA) and business strategy. The ARB prevents "Shadow IT" and ensures that security is designed into projects from the start, not bolted on at the end.

## 2. Membership
- **Chair:** Chief Information Security Officer (CISO) or Chief Technology Officer (CTO).
- **Core Members:** Enterprise Architect, Security Architect, Head of Infrastructure, Lead GRC Analyst.
- **Ad-hoc Members:** Business Sponsor (for the specific project), Legal/DPO (if personal data is involved).

## 3. Meeting Cadence
- **Weekly:** 1-hour meeting to review new project requests and design deviations.
- **Monthly:** Deep-dive review of major strategic initiatives.

## 4. Scope and Authority
The ARB has the authority to:
- **Approve:** Projects that fully comply with the SRA.
- **Approve with Conditions:** Projects that require compensating controls (e.g., a legacy system that cannot support SSO must be placed behind a reverse proxy).
- **Reject:** Projects that introduce unacceptable risk or violate core security principles without a valid business justification.

## 5. The Review Process
1. **Submission:** The project team submits a Solution Design Document (SDD) two days before the meeting.
2. **Review:** The ARB reviews the SDD against the SRA.
3. **Decision:** The ARB issues a formal decision (Approved, Conditional, or Rejected).
4. **Exception Handling:** If a project is rejected but the business seeks an exception, the residual business risk must be accepted by the accountable business or service owner, or by the formally delegated risk owner, and recorded in the risk register. The CISO advises on security exposure and may accept that risk only where the organisation has explicitly delegated that authority.

## Interpretation and tailoring note

The ARB makes architecture decisions within its approved mandate; it does not automatically accept business risk on behalf of the organisation. The accountable business or service owner owns the residual business risk. Risk acceptance must follow the organisation's delegated authority matrix, with CISO, Legal, DPO, Compliance or executive approval where required. Record conditions, expiry, compensating controls and review date.
