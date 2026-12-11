[🇬🇧 Read in English](adm-phases_en.md) | 🇫🇷 Version Française

# Phases de TOGAF ADM : Une Perspective de Sécurité

La méthode de développement d'architecture (ADM) de TOGAF fournit une approche étape par étape de l'architecture d'entreprise. Voici comment la sécurité est intégrée dans chaque phase.

## Phase Préliminaire : Cadres de Sécurité
- **Action :** Définir les cadres de sécurité à utiliser (ISO 27001, NIST CSF 2.0).
- **Artefact :** Principes d'Architecture de Sécurité (ex: "Zero Trust", "Privacy by Design").

## Phase A : Vision de l'Architecture
- **Action :** Le CISO et l'Architecte d'Entreprise définissent les objectifs de sécurité de haut niveau pour l'initiative.
- **Apport Sécurité :** Quel est l'appétit pour le risque de ce projet ? Traitons-nous des données personnelles (PII) ou des données financières critiques ?

## Phase B : Architecture Métier
- **Action :** Cartographier les capacités métier.
- **Apport Sécurité :** Identifier quelles fonctions métier nécessitent le plus haut niveau de protection (ex: le traitement des paiements nécessite une sécurité plus élevée que le menu de la cantine).

## Phase C : Architecture des Systèmes d'Information (Données & Applications)
- **Action :** Concevoir les couches de données et d'applications.
- **Apport Sécurité :** Classification des données (Publique, Interne, Confidentielle, Restreinte). Exigences de sécurité des applications (SAST/DAST, sécurité des API).

## Phase D : Architecture Technologique
- **Action :** Concevoir l'infrastructure (Cloud, Réseau).
- **Apport Sécurité :** Définir l'Architecture de Référence de Sécurité (SRA). Comment sont déployés les pare-feux, l'IAM et le chiffrement ? Quels sont les garde-fous du cloud ?

## Phase E & F : Opportunités, Solutions et Planification de la Migration
- **Action :** Planifier la transition de l'architecture de base vers l'architecture cible.
- **Apport Sécurité :** S'assurer que les contrôles de sécurité ne sont pas contournés pendant la migration. Définir un plan de Gestion des Vulnérabilités pour la période de transition.

## Phase G & H : Gouvernance de la Mise en Œuvre et Gestion des Changements d'Architecture
- **Action :** Superviser la construction et surveiller les changements.
- **Apport Sécurité :** Le Comité d'Architecture (ARB) mène des revues de conformité de sécurité. Tout écart par rapport à la SRA doit être documenté comme une acceptation de risque.

