[Read in English](security-reference-architecture_en.md) | Version Française

# Architecture de Référence de Sécurité (SRA)

## 1. Objectif
La SRA définit les blocs de construction standards pour la sécurité dans toute l'entreprise. Elle empêche chaque projet de réinventer la roue. Si une unité métier souhaite une nouvelle application, elle doit utiliser ces modèles standards.

## 2. Blocs de Construction Fondamentaux

### Gestion des Identités et des Accès (IAM)
- **Standard :** Tous les employés doivent utiliser l'authentification unique (SSO) via Microsoft Entra ID.
- **Contrôle d'Accès :** Le contrôle d'accès basé sur les rôles (RBAC) est obligatoire.
- **Accès Privilégié :** Les comptes Domain Admin sont strictement interdits pour un usage quotidien. Tout accès admin doit passer par un coffre-fort PAM (Privileged Access Management).

### Protection des Données
- **Au Repos :** Toutes les bases de données et tous les buckets de stockage doivent être chiffrés en AES-256.
- **En Transit :** TLS 1.3 est le standard minimum. TLS 1.0 et 1.1 sont bloqués au niveau du périmètre réseau.
- **Classification :** Les données doivent être étiquetées à la création (Publique, Interne, Confidentielle, Restreinte).

### Sécurité du Réseau
- **Zero Trust :** Le réseau interne est considéré comme hostile. La micro-segmentation est appliquée au datacenter.
- **Accès à Distance :** L'accès VPN est restreint. L'accès à distance standard se fait via ZTNA (Zero Trust Network Access) avec vérification de la posture du terminal.

### Surveillance et Journalisation
- **Centralisation :** Tous les logs (pare-feu, application, OS) doivent être transmis au SIEM central.
- **Rétention :** Appliquer une durée documentée et fondée sur le risque, approuvée par les équipes Juridique, Conformité et Gestion documentaire. L'exemple de 90 jours à chaud et 1 an à froid constitue uniquement une base de travail, pas une règle générale de conservation imposée par DORA ; prolonger la durée lorsque des exigences légales, réglementaires, contractuelles ou d'enquête le nécessitent.

## 3. Le Modèle "Déploiement en 48 Heures"
Pour résoudre la frustration métier liée aux revues de sécurité trop lentes, nous définissons un modèle standard d'acquisition SaaS :
1. Le métier demande un outil standard (ex: une nouvelle app de gestion de projet).
2. L'IT vérifie si l'outil supporte le SAML pour le SSO.
3. L'IT vérifie si le fournisseur signe notre accord de traitement des données (DPA) standard.
4. Si l'outil présente un faible risque, ne traite que des catégories de données autorisées, dispose de garanties acceptables concernant les transferts et sous-traitants, prend en charge SSO/MFA, respecte les exigences de sécurité de base et prévoit une stratégie de sortie approuvée, une revue accélérée de 48 heures peut être utilisée. Les services à risque élevé, critiques ou traitant des données sensibles nécessitent une évaluation complète de l'architecture, de la confidentialité, de la sécurité et des risques liés aux tiers ; aucune approbation automatique.

