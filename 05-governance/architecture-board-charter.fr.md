[Read in English](architecture-board-charter_en.md) | Version Française

# Charte du Comité d'Architecture (ARB)

## 1. Objectif
Le Comité d'Architecture (ARB) existe pour garantir que tous les projets technologiques sont alignés sur l'Architecture de Référence de Sécurité (SRA) et la stratégie métier de l'entreprise. L'ARB prévient le "Shadow IT" et s'assure que la sécurité est conçue dès le départ dans les projets, et non ajoutée à la fin.

## 2. Composition
- **Président :** Chief Information Security Officer (CISO) ou Chief Technology Officer (CTO).
- **Membres Principaux :** Architecte d'Entreprise, Architecte Sécurité, Responsable Infrastructure, Analyste GRC Principal.
- **Membres Ad-hoc :** Sponsor Métier (pour le projet spécifique), Juridique/DPO (si des données personnelles sont impliquées).

## 3. Fréquence des Réunions
- **Hebdomadaire :** Réunion d'une heure pour examiner les nouvelles demandes de projets et les écarts de conception.
- **Mensuelle :** Revue approfondie des initiatives stratégiques majeures.

## 4. Périmètre et Autorité
L'ARB a l'autorité pour :
- **Approuver :** Les projets qui sont pleinement conformes à la SRA.
- **Approuver sous Conditions :** Les projets qui nécessitent des contrôles compensatoires (ex: un système hérité qui ne peut pas supporter le SSO doit être placé derrière un proxy inverse).
- **Rejeter :** Les projets qui introduisent un risque inacceptable ou violent les principes de sécurité fondamentaux sans justification métier valable.

## 5. Le Processus de Revue
1. **Soumission :** L'équipe projet soumet un Document de Conception de Solution (SDD) deux jours avant la réunion.
2. **Revue :** L'ARB examine le SDD par rapport à la SRA.
3. **Décision :** L'ARB émet une décision formelle (Approuvé, Conditionnel ou Rejeté).
4. **Gestion des exceptions :** Si un projet est rejeté mais que le métier sollicite une dérogation, le risque métier résiduel doit être accepté par le responsable métier ou de service, ou par le propriétaire du risque formellement délégataire, puis consigné dans le registre des risques. Le RSSI conseille sur l'exposition de sécurité et ne peut accepter ce risque que si cette autorité lui a été explicitement déléguée.

## Note d'interprétation et d'adaptation

L'ARB prend des décisions d'architecture dans les limites de son mandat approuvé ; il n'accepte pas automatiquement le risque métier au nom de l'organisation. Le responsable métier ou de service demeure redevable du risque résiduel. L'acceptation du risque doit respecter la matrice de délégation de l'organisation, avec approbation du RSSI, du Juridique, du DPO, de la Conformité ou de la direction générale lorsque nécessaire. Consigner les conditions, l'expiration, les mesures compensatoires et la date de revue.
