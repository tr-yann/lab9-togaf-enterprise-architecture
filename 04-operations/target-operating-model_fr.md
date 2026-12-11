[🇬🇧 Read in English](target-operating-model_en.md) | 🇫🇷 Version Française

# Target Operating Model (TOM) pour la Sécurité

## 1. Le Problème Actuel
La sécurité est actuellement une équipe centralisée de 5 personnes au siège. Elle tente d'examiner chaque projet, ce qui crée un goulot d'étranglement. Les unités métier (ex: la succursale de Londres) ont commencé à embaucher leur propre personnel de sécurité IT pour contourner le siège.

## 2. L'État Futur : Le Modèle "Hub and Spoke"
Nous passons à un modèle fédéré, géré par un Hub central.

### Le Hub Central (Siège)
- **Rôles :** CISO, Architectes Sécurité, Analystes GRC.
- **Responsabilités :** Définir l'Architecture de Référence de Sécurité (SRA), gérer le risque d'entreprise, faire fonctionner le SOC et gérer les déclarations réglementaires (DORA/NIS2).

### Les Spokes (Unités Métier / Géographies)
- **Rôles :** Responsables de la Sécurité Locale (LSO).
- **Responsabilités :** Appliquer la SRA localement, gérer la conformité locale (ex: lois locales sur la protection des données) et servir de premier point de contact pour les besoins métier locaux.

## 3. La Matrice RACI
Pour éliminer le problème des "rôles peu clairs" identifié lors de l'audit :

| Activité | CISO Central | Responsable Sécurité Local | Opérations IT |
| :--- | :--- | :--- | :--- |
| Définir la Politique de Sécurité | **A** (Responsable) | C (Consulté) | I (Informé) |
| Mettre en œuvre les Contrôles | I | **A** | R (Réalise) |
| Réponse aux Incidents (Majeurs) | **A** / R | C | R |
| Approuver un Nouvel Outil SaaS | I | **A** (si dans la SRA) | R |

*(A = Accountable/Responsable final, R = Responsible/Réalise, C = Consulted/Consulté, I = Informed/Informé)*
