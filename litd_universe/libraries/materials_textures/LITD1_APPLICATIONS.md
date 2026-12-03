# Matériaux et textures : applications LITD 1

- **Date et révision de référence :** 3 décembre 2026 ; état de la PR #688 à `c96080c` avant cet enrichissement.
- **Statut :** `experimental` pour les applications et épreuves proposées ; aucun changement de canon. **Utilité :** prioritaire.
- **Confiance :** élevée sur la couverture de l’index vérifié ; moyenne sur le transfert des références à LITD. Les contrôles proposés ne sont pas exécutés.
- **Systèmes LITD :** Relief pictural des combattants, décors et suivi des droits.
- **Cadre :** complément de l'[index encyclopédique](ENCYCLOPEDIC_INDEX_V2.md) et du [catalogue](CATALOG_V1.md), laissés intacts. [Bilan transversal](../../../docs/research/LITD1_BILAN_COUVERTURE_BIBLIOTHEQUES_2026-12-03.md).

## Familles

- **Application LITD :** Échantillonner pierre, terre, bois, textile et métal sur des zones qui ont une fonction dans un lieu LITD ; réserver les accumulations à des causes visibles.
- **Limite ou vérification :** Un même dépôt ne se comporte pas comme une matière structurelle ; noter substrat et échelle.

## Paramètres PBR/conception

- **Application LITD :** Dans la 2D illustrée, séparer valeur peinte, reflet et relief facultatif. La carte normale Godot est un outil de lumière, pas l’équivalent intégral d’un matériau PBR 3D.
- **Limite ou vérification :** Comparer à la version sans relief sous la lumière du jeu ; écarter celles qui masquent la silhouette.

## États de vie

- **Application LITD :** L’usure suit contact et entretien : une poignée fréquemment touchée et une tranche exposée racontent des histoires différentes.
- **Limite ou vérification :** Éviter une patine uniforme ; chaque trace importante doit avoir une cause plausible.

## Méthode

- **Application LITD :** Créer des planches originales et consigner source, provenance, méthode et droits de tout matériau tiers.
- **Limite ou vérification :** Ne rien importer d’un scan ou d’une photo si son droit reste ambigu ; revue de lisibilité et d’échelle avant réemploi.

## Sources et conditions de réemploi

- [Godot — CanvasTexture](https://docs.godotengine.org/en/stable/classes/class_canvastexture.html) : référence moteur : textures diffuse, normale et spéculaire.
- [Godot — lumières et ombres 2D](https://docs.godotengine.org/en/stable/tutorials/2d/2d_lights_and_shadows.html) : capacités et limites des éclairages 2D.
- [Getty Conservation Institute — peintures murales](https://www.getty.edu/projects/valley-of-queens/conservation-of-wall-paintings-and-site-elements/) : retour de conservation sur support, surfaces et état visible.
- [Getty — The Color of Life](https://www.getty.edu/art/exhibitions/color_of_life/index.html) : exposition sur la polychromie, distinction entre traces et restitution.
- [Creative Commons — licences](https://creativecommons.org/share-your-work/cclicenses/) : identifier les conditions ; ne détermine pas les droits d’un fichier précis.
- [LITD — projet Godot](../../../project.godot) : configuration du moteur et cibles déclarées.

Sources consultées le 3 décembre 2026. Toute source externe reste `REFERENCE_ONLY` dans ce lot ; aucun fichier tiers n’est importé et aucun droit de production n’est déduit. Les sources éclairent les principes ; les applications ci-dessus sont des propositions LITD, non des résultats démontrés. Revalider sur changement du canon pertinent, de la version de l’outil, de la référence ou des résultats d’un premier essai. Pour les pratiques vivantes et les objets sensibles, vérifier aussi les conditions propres à la communauté et ne pas assimiler visibilité publique et permission de réemploi.

## Étude approfondie liée

- [MAT-02-03](ETUDE_RUGOSITE.md) : étude documentaire rédigée, application expérimentale ; aucun essai en jeu réalisé.

- `MAT-02-04` : [réflexion, étude documentaire](ETUDE_REFLEXION.md) ; application et essai proposés, non exécutés.

## Paramètres et provenance : études de détail

- [MAT-02 Paramètres PBR/conception](ETUDE_PARAMETRES_PBR_CONCEPTION.md) : synthèse et 19 études d’index, dont les deux études existantes sur la rugosité et la réflexion. Comparaison du peint seul et du relief local, causalité des altérations sur les décors.
- [MAT-04 Méthode](ETUDE_METHODE_TEXTURES.md) : synthèse et trois études d’index sur le classement des sources, les textures originales ou licenciées et la traçabilité.
- Couverture de la bibliothèque : 2/4 thèmes et 22/68 occurrences d’index en études rédigées. Familles et États de vie restent ouverts, ainsi que le recoupement des compléments hors index. Aucun essai effectué, aucune adoption de réglage, aucun actif tiers importé.

## Familles : comparaison des signatures de matière

- [MAT-01 Familles](ETUDE_FAMILLES_MATERIAUX.md) : synthèse et 30 études d’index. Distingue structure, revêtement, dépôt et contexte d’usage dans des épreuves proposées sur accessoires et décors. Couverture cumulée : 3/4 thèmes et 52/68 occurrences d’index, sans essai en jeu. Les 16 États de vie et le recoupement des compléments restent ouverts.

## États de vie : comparer état initial et traces successives

- [MAT-03 États de vie](ETUDE_ETATS_DE_VIE.md) : synthèse et 16 études d’index. Couverture cumulée des quatre rubriques : 4/4 thèmes et 68/68 occurrences d’index. Les compléments de la notice, des références initiales et du catalogue restent à recouper et à qualifier. Aucun essai ni changement de décision.

## Compléments de la notice, du catalogue et des références

- [Recoupement des compléments](BILAN_RECONCILIATION_MATERIAUX.md) : 73 candidats séparés de l’index, 18 études rédigées. Premier lot : roches, terre, maçonneries et laques. 55 compléments ouverts ; couverture de l’index inchangée, sans essai en jeu.

- Deuxième passe hors index : 12 compléments de métaux et 9 de textiles/assemblages. [Bilan de recoupement](BILAN_RECONCILIATION_MATERIAUX.md) : 39/73 compléments étudiés, 34 ouverts. Aucun changement de décision ni import d’actif.

- Troisième passe hors index : 34 études, couvrant bois, céramiques, verre, autres matériaux, altérations et pistes de création originale. [Bilan de couverture](BILAN_RECONCILIATION_MATERIAUX.md) : **73/73 compléments, 4/4 thèmes et 68/68 entrées d’index** documentés sur ce corpus. Aucun essai en jeu.
