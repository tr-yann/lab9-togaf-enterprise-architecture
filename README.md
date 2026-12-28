# Lab 9: TOGAF Enterprise Architecture for Cybersecurity

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
A rapidly growing financial institution has accumulated a complex web of legacy systems, cloud services, and third-party SaaS applications. The security controls are fragmented, and the business is frustrated by slow security approvals. The CTO and CISO require a strategic Enterprise Architecture approach (using TOGAF ADM) to align security with business capabilities and design a Target Operating Model (TOM).

## Key Features
- **TOGAF ADM Alignment:** Applying the Architecture Development Method (ADM) phases from a security perspective.
- **Business Capability Map:** Mapping security controls to specific business functions (e.g., Payments, Onboarding, HR).
- **Security Reference Architecture (SRA):** A blueprint for how security services (IAM, SIEM, Encryption) are delivered to the enterprise.
- **Target Operating Model (TOM):** Defining the future state of the security organization (Centralized vs. Federated).
- **Architecture Governance:** An Architecture Review Board (ARB) charter to ensure compliance with the SRA.

## Repository Structure
- `01-context/`: Business problem and scope.
- `02-architecture/`: TOGAF ADM phases applied to security.
- `03-implementation/`: Capability map and Security Reference Architecture.
- `04-operations/`: Target Operating Model and operating procedures.
- `05-governance/`: Architecture Review Board (ARB) charter.

---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

<a id="french-version"></a>
# Lab 9 : Architecture d'Entreprise TOGAF pour la Cybersécurité

## Le Problème Métier
Une institution financière en forte croissance a accumulé un réseau complexe de systèmes hérités, de services cloud et d'applications SaaS tierces. Les contrôles de sécurité sont fragmentés et les métiers sont frustrés par la lenteur des approbations de sécurité. Le CTO et le CISO exigent une approche stratégique d'Architecture d'Entreprise (utilisant TOGAF ADM) pour aligner la sécurité sur les capacités métier et concevoir un Target Operating Model (TOM).

## Fonctionnalités Clés
- **Alignement sur TOGAF ADM :** Application de la méthode de développement d'architecture (ADM) du point de vue de la sécurité.
- **Cartographie des Capacités Métier :** Mappage des contrôles de sécurité aux fonctions métier spécifiques (ex: Paiements, Onboarding, RH).
- **Architecture de Référence de Sécurité (SRA) :** Un plan directeur pour la façon dont les services de sécurité (IAM, SIEM, Chiffrement) sont fournis à l'entreprise.
- **Target Operating Model (TOM) :** Définition de l'état futur de l'organisation de sécurité (Centralisé vs. Fédéré).
- **Gouvernance de l'Architecture :** Une charte du Comité d'Architecture (ARB) pour garantir la conformité avec la SRA.

## Structure du Répertoire
- `01-context/` : Problème métier et périmètre.
- `02-architecture/` : Les phases de TOGAF ADM appliquées à la sécurité.
- `03-implementation/` : Cartographie des capacités et Architecture de Référence de Sécurité.
- `04-operations/` : Target Operating Model et procédures opérationnelles.
- `05-governance/` : Charte du Comité d'Architecture (ARB).

</details>

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE_EN_FR.md)


## Capability investment portfolio decision model / Modèle de décision du portefeuille de capacités

- [Capability investment methodology (EN/FR)](05-governance/capability-investment-decision-model_en_fr.md)
- [Deterministic portfolio optimiser](03-implementation/capability_portfolio.py)
- [Automated optimisation and governance tests](tests/test_capability_portfolio.py)

## Governance and assurance work product / Livrable de gouvernance et d'assurance

- [architecture investment governance (EN/FR)](05-governance/architecture-investment-governance_en_fr.md)


## Scenario status / Statut du scénario

This is an illustrative enterprise-architecture case study. The institution, stakeholders, operating model and service objectives are hypothetical; they are not evidence of an actual client engagement or implemented target architecture.

Il s’agit d’une étude de cas illustrative d’architecture d’entreprise. L’institution, les parties prenantes, le modèle opérationnel et les objectifs de service sont hypothétiques ; ils ne constituent pas la preuve d’une mission client réelle ni d’une architecture cible mise en œuvre.
