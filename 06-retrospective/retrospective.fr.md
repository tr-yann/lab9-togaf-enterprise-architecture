[Read in English](retrospective_en.md) | Version Française

# Retour d'Expérience : Lab 9

## Ce qui a bien fonctionné
- **Alignement Métier :** La Cartographie des Capacités Métier a fait passer la conversation de "nous avons besoin d'un pare-feu" à "comment protégeons-nous la capacité de Traitement des Paiements". C'est exactement comme cela qu'un CTO veut penser.
- **Agilité :** La « revue en 48 heures » est un objectif de service accéléré pour les demandes à faible risque éligibles ; elle ne prouve pas que tout service peut être approuvé en sécurité dans ce délai. L'approbation reste conditionnée au périmètre, aux preuves, à la classification des données, à l'évaluation du fournisseur et des transferts, ainsi qu'à une décision de risque prise par une personne habilitée.

## Ce que je ferais différemment
- **Adhésion des Parties Prenantes :** En réalité, le déploiement d'un modèle Hub and Spoke nécessite un capital politique important. J'aurais ajouté une section sur la "Gestion du Changement" pour aborder comment convaincre les succursales locales d'abandonner leurs équipes IT fantômes.
- **Outillage :** J'inclurais une section sur la façon d'utiliser les outils d'Architecture d'Entreprise (comme LeanIX ou Ardoq) pour automatiser le mappage des capacités métier aux actifs IT.

## Risques Résiduels
- L'ARB repose sur l'honnêteté des équipes projet dans leurs Documents de Conception de Solution. Si une équipe cache un détail technique, l'ARB pourrait manquer un risque.
- Le cadre TOGAF est lourd. L'appliquer à de petits projets agiles peut les ralentir. Le "modèle 48 heures" atténue cela, mais la gouvernance doit rester flexible.

## Note sur les preuves et l'interprétation

La revue en 48 heures est un objectif de service accéléré pour les demandes à faible risque éligibles ; elle ne prouve pas que tout service SaaS peut être approuvé en sécurité dans ce délai. L'approbation reste conditionnée au périmètre, aux preuves, à la classification des données, à l'évaluation des transferts et du fournisseur, ainsi qu'à une décision de risque prise par une personne habilitée.
