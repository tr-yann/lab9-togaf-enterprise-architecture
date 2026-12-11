[🇬🇧 Read in English](business-capability-map_en.md) | 🇫🇷 Version Française

# Cartographie des Capacités Métier & Overlay de Sécurité

## 1. Les Capacités Métier
La banque opère sur cinq capacités métier principales :
1. **Onboarding Client (KYC)**
2. **Traitement des Paiements (Transactions)**
3. **Gestion des Investissements (Portefeuilles)**
4. **Support Client (Helpdesk)**
5. **RH & Finance d'Entreprise (Interne)**

## 2. L'Overlay de Sécurité
Toutes les capacités ne nécessitent pas le même niveau de sécurité. Nous appliquons la "Triade CID" en fonction de l'impact métier :

| Capacité Métier | Confidentialité | Intégrité | Disponibilité | Niveau de Sécurité |
| :--- | :--- | :--- | :--- | :--- |
| Onboarding Client | Élevée (PII/Financier) | Élevée (Risque de fraude) | Moyenne | **Tier 1** |
| Traitement des Paiements | Élevée | Critique (Financier) | Critique (Arrêt = perte de revenus) | **Tier 1** |
| Gestion des Investissements | Élevée | Élevée | Moyenne | **Tier 2** |
| Support Client | Moyenne | Faible | Élevée | **Tier 2** |
| RH & Finance d'Entreprise | Moyenne | Moyenne | Faible | **Tier 3** |

## 3. Contrôles de Sécurité par Niveau

### Tier 1 (Critique)
- **Identité :** MFA strict, PAM (Privileged Access Management) pour tous les admins.
- **Données :** Chiffrement de bout en bout (TLS 1.3, AES-256 au repos), Tokenisation.
- **Surveillance :** Surveillance SOC 24/7, alertes SIEM sur toute anomalie.
- **Architecture :** Zero Trust Network Access (ZTNA). Aucune exposition directe à Internet.

### Tier 2 (Standard)
- **Identité :** MFA standard pour l'accès à distance.
- **Données :** Chiffrement au repos.
- **Surveillance :** Alertes SIEM pendant les heures de bureau.
- **Architecture :** Protection par pare-feu applicatif (WAF).

### Tier 3 (Interne)
- **Identité :** Identifiants d'entreprise standard.
- **Données :** Sauvegarde standard.
- **Surveillance :** Protection standard des terminaux (EDR).
- **Architecture :** Segmentation du réseau.

