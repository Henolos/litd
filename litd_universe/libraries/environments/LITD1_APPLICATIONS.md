# Environnements : applications LITD 1

- **Date et révision de référence :** 3 décembre 2026 ; état de la PR #688 à `c96080c` avant cet enrichissement.
- **Statut :** `experimental` pour les applications et épreuves proposées ; aucun changement de canon. **Utilité :** prioritaire.
- **Confiance :** élevée sur la couverture de l’index vérifié ; moyenne sur le transfert des références à LITD. Les contrôles proposés ne sont pas exécutés.
- **Systèmes LITD :** Biomes, régions, donjons et disposition des nœuds.
- **Cadre :** complément de l'[index encyclopédique](ENCYCLOPEDIC_INDEX_V2.md) et du [catalogue](CATALOG_V1.md), laissés intacts. [Bilan transversal](../../../docs/research/LITD1_BILAN_COUVERTURE_BIBLIOTHEQUES_2026-12-03.md).

## Climat

- **Application LITD :** Faire différer deux variantes par visibilité, vent et comportement du sol plutôt que par une simple palette. Lier chaque différence à une information utile à la carte.
- **Limite ou vérification :** Pas de modificateur de déplacement ou règle météo nouvelle : la proposition concerne la lecture du biome.

## Relief

- **Application LITD :** Le relief organise la circulation, les vues lointaines et les ruptures entre nœuds. Comparer gorge, plateau et falaise pour séparer axe de passage et repère visuel.
- **Limite ou vérification :** Documenter pourquoi le raccourci existe et pourquoi une pente n’est pas franchissable.

## Eau

- **Application LITD :** Distinguer ruissellement, stagnation et arrivée souterraine : ce sont des causes différentes pour une zone humide ou un passage saisonnier.
- **Limite ou vérification :** Le sens de circulation et le niveau amont/aval doivent rester cohérents à l’échelle de la carte.

## Sous-sol

- **Application LITD :** Séparer cavité karstique, tunnel d’origine volcanique et galerie creusée : texture, section et traces d’activité ne racontent pas la même origine.
- **Limite ou vérification :** Identifier roche/eau ou outil responsable ; ne pas faire d’une explication géologique un simulateur de jeu.

## Anthropisation

- **Application LITD :** Un chemin abandonné, une digue entretenue et une carrière épuisée donnent trois temporalités d’occupation humaine. Lier cet état aux nœuds autour du lieu.
- **Limite ou vérification :** Distinguer constat observable, cause supposée et événement canonique confirmé.

## Sources et conditions de réemploi

- [National Park Service — climat du réseau Sonoran Desert](https://home.nps.gov/im/sodn/climate.htm) : exemple régional de variables observées, non un modèle universel.
- [USGS — eaux souterraines et cycle de l’eau](https://www.usgs.gov/water-science-school/science/groundwater-flow-and-water-cycle) : relation entre nappe, zones humides et cours d’eau.
- [USGS — ruissellement](https://www.usgs.gov/water-science-school/science/runoff-surface-and-overland-water-runoff) : trajet et conditions d’écoulement en surface.
- [National Park Service — érosion](https://www.nps.gov/subjects/erosion/about.htm) : agents de l’érosion et distinction de processus.
- [National Park Service — grottes de dissolution](https://www.nps.gov/subjects/caves/solution-caves.htm) : mécanisme géologique naturel de référence.
- [UNESCO — Grand Canal de Chine](https://whc.unesco.org/en/list/1443/) : cas d’infrastructure de circulation et d’échanges.
- [LITD — document maître](../../../docs/conception/LITD1_DOCUMENT_MAITRE.md) : cadrage et état des décisions LITD 1.

Sources consultées le 3 décembre 2026. Toute source externe reste `REFERENCE_ONLY` dans ce lot ; aucun fichier tiers n’est importé et aucun droit de production n’est déduit. Les sources éclairent les principes ; les applications ci-dessus sont des propositions LITD, non des résultats démontrés. Revalider sur changement du canon pertinent, de la version de l’outil, de la référence ou des résultats d’un premier essai. Pour les pratiques vivantes et les objets sensibles, vérifier aussi les conditions propres à la communauté et ne pas assimiler visibilité publique et permission de réemploi.

## Étude approfondie liée

- [ENV-02-09](ETUDE_KARST.md) : étude documentaire rédigée, application expérimentale ; aucun essai en jeu réalisé.

- `ENV-02-06` : [gorge, étude documentaire](ETUDE_GORGE.md) ; application et essai proposés, non exécutés.

## Climat et Relief : études de détail

- [ENV-01 Climat](ETUDE_CLIMATS.md) : synthèse et neuf études. Compare saisonnalité, humidité, climat et topographie sans modifier les règles du jeu.
- [ENV-02 Relief](ETUDE_RELIEFS.md) : synthèse et seize études, dont karst et gorge déjà rédigés. Compare forme, origine et circulation sans nouvelle liaison.
- Couverture d’index de la bibliothèque : 2/5 thèmes et 25/60 occurrences étudiés. Eau, Sous-sol, Anthropisation et le recoupement des compléments restent ouverts. Aucun essai exécuté.

## Eau et Sous-sol : études de détail

- [ENV-03 Eau](ETUDE_EAU_ENVIRONNEMENTS.md) : synthèse et treize études. Distinction du cycle, de la continuité d’interface et des accès jouables.
- [ENV-04 Sous-sol](ETUDE_SOUS_SOL.md) : synthèse et huit études. Distinction de la section visible, de la genèse et des connexions de donjon, sans nouvelle liaison.
- Couverture d’index de la bibliothèque : 4/5 thèmes et 46/60 entrées documentés. Anthropisation et recoupement des compléments restent à couvrir. Aucun essai en jeu.

## Anthropisation : études de détail

- [ENV-05 Anthropisation](ETUDE_ANTHROPISATION.md) : synthèse et quatorze études, qui distinguent occupation, traces d’usages passés et accès canoniques.
- Index d’Environnements entièrement couvert : 5/5 thèmes et 60/60 entrées documentés. Les compléments de la notice, des références initiales et du catalogue restent à recouper et étudier. Aucun essai en jeu.

## Compléments de la notice, du catalogue et des références

- [Recoupement des compléments](BILAN_RECONCILIATION_ENVIRONNEMENTS.md) : 50 candidats séparés de l’index, 21 études rédigées. Premier lot : biomes terrestres, formes régionales, torrents et interfaces littorales. 29 compléments ouverts ; couverture de l’index inchangée, sans essai en jeu.

- Deuxième passe hors index : 29 études, couvrant large, sous-sol, occupation, phénomènes et axes transversaux. [Bilan de couverture](BILAN_RECONCILIATION_ENVIRONNEMENTS.md) : **50/50 compléments, 5/5 thèmes et 60/60 entrées d’index** documentés sur ce corpus. Aucun essai en jeu.
