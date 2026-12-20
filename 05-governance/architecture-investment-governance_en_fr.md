# Architecture investment governance and design authority

**Status:** Illustrative portfolio work product; the scenario is fictional and is not a client architecture or implementation.

## Objective
Make architecture decisions traceable to business capabilities, risk appetite, investment priorities and measurable outcomes. The Architecture Review Board (ARB) is a decision forum, not a substitute for accountable business owners or delivery teams.

## Decision rights
| Decision | Proposes | Consulted | Approves / accountable |
|---|---|---|---|
| Business capability priority | Business portfolio lead | Enterprise architect, finance, security | Executive sponsor |
| Target-state architecture | Domain architect | Operations, security, data, procurement | Design authority / ARB |
| Security or standards exception | Service owner | CISO, architecture, legal/privacy as relevant | Delegated risk owner |
| Material technology investment | Product/service owner | Architecture, finance, procurement, security | Investment committee |
| Transition and decommissioning | Delivery lead | Operations, business continuity, suppliers | Service owner |

## Architecture decision record
- Decision ID, date, status and accountable owner.
- Business driver and capability affected.
- Options considered, including the status quo.
- Security, privacy, resilience, interoperability and supplier implications.
- Lifecycle cost and operating model impact.
- Dependencies, assumptions and unresolved constraints.
- Decision rationale, dissent and conditions.
- Review trigger, expiry or revisit date.

## Portfolio-level controls
1. Maintain a capability-to-application-to-service map with accountable owners.
2. Identify duplicated capabilities, unsupported platforms and single-supplier dependencies.
3. Link each material architecture gap to a funded initiative, accepted risk or explicit deferral.
4. Track standards exceptions with owner, compensating control and expiry.
5. Require transition plans covering data migration, operational readiness, rollback and decommissioning.

## Outcome measures
| Measure | Definition / interpretation |
|---|---|
| Decision lead time | Median elapsed time from complete submission to decision |
| Exception ageing | Open exceptions by age and expiry horizon |
| Technology lifecycle exposure | Critical services on unsupported or end-of-life components |
| Reuse | Approved shared capabilities reused by delivery initiatives |
| Delivery conformance | Sampled initiatives meeting approved architecture conditions |
| Benefit realisation | Actual outcome against the investment case, with data owner |

## Review cadence
Monthly operational design review; quarterly architecture and investment portfolio review; annual target-state and principles refresh. Trigger an out-of-cycle review after a major acquisition, material regulatory change, critical supplier event or significant business-model change.

## Assurance checklist
- Is the business capability and accountable owner explicit?
- Are options and trade-offs documented rather than presenting one predetermined solution?
- Are security and resilience requirements testable and assigned?
- Are exceptions time-bound and visible to the relevant risk owner?
- Does the roadmap include funding, dependencies, operational ownership and retirement of legacy components?

## Limitations
This template supports architecture governance. It does not claim TOGAF certification, formal architecture approval or production implementation.


---

# Gouvernance des investissements d'architecture et autorité de conception

**Statut :** livrable illustratif de portfolio ; le scénario est fictif et ne constitue ni une architecture client ni une mise en œuvre réelle.

## Objectif
Rendre les décisions d'architecture traçables par rapport aux capacités métier, à l'appétence au risque, aux priorités d'investissement et aux résultats mesurables. Le comité d'architecture (ARB) est une instance de décision ; il ne remplace ni les propriétaires métier responsables ni les équipes de réalisation.

## Droits de décision
| Décision | Propose | Consultés | Approuve / responsable |
|---|---|---|---|
| Priorité d'une capacité métier | Responsable portefeuille métier | Architecte d'entreprise, finance, sécurité | Sponsor exécutif |
| Architecture cible | Architecte de domaine | Exploitation, sécurité, données, achats | Autorité de conception / ARB |
| Dérogation sécurité ou normes | Propriétaire du service | CISO, architecture, juridique/vie privée selon le cas | Propriétaire du risque délégataire |
| Investissement technologique significatif | Propriétaire produit/service | Architecture, finance, achats, sécurité | Comité d'investissement |
| Transition et retrait | Responsable de réalisation | Exploitation, continuité, fournisseurs | Propriétaire du service |

## Fiche de décision d'architecture
- Identifiant, date, statut et responsable de la décision.
- Enjeu métier et capacité concernée.
- Options étudiées, y compris le statu quo.
- Implications en matière de sécurité, vie privée, résilience, interopérabilité et fournisseurs.
- Coût sur le cycle de vie et impact sur le modèle opérationnel.
- Dépendances, hypothèses et contraintes non résolues.
- Justification, avis divergents et conditions.
- Déclencheur de revue, date d'expiration ou de réexamen.

## Contrôles au niveau du portefeuille
1. Maintenir une cartographie capacités-applications-services avec des propriétaires identifiés.
2. Identifier les capacités redondantes, plateformes non supportées et dépendances à un fournisseur unique.
3. Relier chaque écart d'architecture significatif à une initiative financée, un risque accepté ou un report explicite.
4. Suivre les dérogations aux normes avec responsable, mesure compensatoire et échéance.
5. Exiger des plans de transition couvrant migration des données, préparation opérationnelle, retour arrière et retrait.

## Mesures de résultats
| Mesure | Définition / interprétation |
|---|---|
| Délai de décision | Délai médian entre dossier complet et décision |
| Ancienneté des dérogations | Dérogations ouvertes par ancienneté et horizon d'échéance |
| Exposition au cycle de vie | Services critiques reposant sur des composants non supportés ou en fin de vie |
| Réutilisation | Capacités partagées approuvées et réutilisées par les projets |
| Conformité de réalisation | Échantillon de projets respectant les conditions d'architecture approuvées |
| Réalisation des bénéfices | Résultat réel comparé au dossier d'investissement, avec propriétaire des données |

## Cadence de revue
Revue opérationnelle mensuelle de conception ; revue trimestrielle du portefeuille d'architecture et d'investissement ; actualisation annuelle de l'architecture cible et des principes. Déclencher une revue exceptionnelle après une acquisition majeure, une évolution réglementaire importante, un incident fournisseur critique ou un changement significatif du modèle économique.

## Liste de contrôle d'assurance
- La capacité métier et son propriétaire responsable sont-ils explicites ?
- Les options et arbitrages sont-ils documentés plutôt que de présenter une solution prédéterminée ?
- Les exigences de sécurité et de résilience sont-elles testables et attribuées ?
- Les dérogations sont-elles limitées dans le temps et visibles du propriétaire du risque concerné ?
- La feuille de route couvre-t-elle financement, dépendances, responsabilité opérationnelle et retrait des composants historiques ?

## Limites
Ce modèle soutient la gouvernance d'architecture. Il ne revendique ni certification TOGAF, ni approbation formelle d'architecture, ni mise en production.
