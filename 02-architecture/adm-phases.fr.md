[Read in English](adm-phases_en.md) | Version Française

# Phases de TOGAF ADM : une perspective de sécurité

La méthode de développement d'architecture (ADM) de TOGAF fournit une approche structurée de l'architecture d'entreprise. Voici comment la sécurité peut être intégrée à chaque phase.

## Phase préliminaire : cadres de sécurité
- **Action :** définir les cadres de sécurité à utiliser (ISO 27001, NIST CSF 2.0).
- **Livrable :** principes d'architecture de sécurité (par exemple, Zero Trust et Privacy by Design).

## Phase A : vision de l'architecture
- **Action :** le RSSI et l'architecte d'entreprise définissent les objectifs de sécurité de haut niveau de l'initiative.
- **Contribution sécurité :** quel est l'appétit pour le risque du projet ? Traite-t-il des données personnelles ou des données financières critiques ?

## Phase B : architecture métier
- **Action :** cartographier les capacités métier.
- **Contribution sécurité :** identifier les fonctions métier qui nécessitent le niveau de protection le plus élevé (par exemple, le traitement des paiements exige une protection supérieure à celle du menu de la cantine).

## Phase C : architecture des systèmes d'information (données et applications)
- **Action :** concevoir les couches de données et d'applications.
- **Contribution sécurité :** classifier les données (publiques, internes, confidentielles, restreintes) et définir les exigences de sécurité applicative (SAST/DAST, sécurité des API).

## Phase D : architecture technologique
- **Action :** concevoir l'infrastructure (cloud, réseau).
- **Contribution sécurité :** définir l'architecture de référence de sécurité (SRA). Comment les pare-feux, l'IAM et le chiffrement sont-ils déployés ? Quels garde-fous cloud sont nécessaires ?

## Phases E et F : opportunités, solutions et planification de la migration
- **Action :** planifier la transition de l'architecture de référence vers l'architecture cible.
- **Contribution sécurité :** veiller à ce que les contrôles de sécurité ne soient pas contournés pendant la migration et définir un plan de gestion des vulnérabilités pour la période de transition.

## Phases G et H : gouvernance de la mise en œuvre et gestion des changements d'architecture
- **Action :** superviser la réalisation et surveiller les changements.
- **Contribution sécurité :** le comité d'architecture (ARB) mène les revues de conformité de sécurité. Tout écart par rapport à la SRA doit être documenté, assorti d'un responsable et traité selon le processus d'acceptation des risques.
