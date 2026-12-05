# LITD 1 : bilan de couverture des bibliothèques

**Date :** 3 décembre 2026. **Statut :** premier enrichissement transversal terminé en rédaction ; propositions expérimentales, intégration non fusionnée. **Périmètre :** PR #688 uniquement.

## Ce qui a été fait

- Lecture des 19 index encyclopédiques, de leurs 19 catalogues, des règles des bibliothèques, du protocole Veilleur et du document maître.
- Correspondance bijective entre les rubriques explicites des 19 index et **83 applications**. Chaque application décrit une utilité propre à LITD et une limite, un test ou une condition de non-adoption.
- **50 références Internet distinctes**, accompagnées de sources internes. Les références couvrent notamment notices de collections, documentation moteur, données d’observation, dossiers de patrimoine, guides et quelques synthèses savantes identifiées comme telles. Elles ne couvrent pas de façon égale toutes les traditions ou tous les sous-thèmes.
- **19 annexes** dans les bibliothèques existantes : 14 créées, cinq déjà présentes complétées. Les deux fiches rig 2D et HUD sont conservées et reliées. Aucun index, catalogue ou fichier gelé n’est révisé. Aucun asset tiers, aucune règle de gameplay et aucun outil ajouté.

## Couverture par bibliothèque

| Bibliothèque | Rubriques | Usage pour LITD |
|---|---:|---|
| [Références artistiques](../../litd_universe/libraries/artistic_references/LITD1_APPLICATIONS.md) | 4 | Direction artistique, composition des lieux et hiérarchie visuelle. |
| [Cultures et architectures](../../litd_universe/libraries/cultures_architecture/LITD1_APPLICATIONS.md) | 5 | Refuge, villes et cartes d’exploration à nœuds. |
| [Sculptures](../../litd_universe/libraries/sculptures/LITD1_APPLICATIONS.md) | 4 | Décor de seuil, vestiges et signalement des lieux. |
| [Peintures](../../litd_universe/libraries/paintings/LITD1_APPLICATIONS.md) | 4 | Biomes, lisibilité de l’exploration et mise en scène. |
| [Mosaïques et dessins](../../litd_universe/libraries/mosaics_drawings/LITD1_APPLICATIONS.md) | 4 | Cartes, repères, manuscrits et décors de trajet. |
| [Matériaux et textures](../../litd_universe/libraries/materials_textures/LITD1_APPLICATIONS.md) | 4 | Relief pictural des combattants, décors et suivi des droits. |
| [Environnements](../../litd_universe/libraries/environments/LITD1_APPLICATIONS.md) | 5 | Biomes, régions, donjons et disposition des nœuds. |
| [Végétation](../../litd_universe/libraries/vegetation/LITD1_APPLICATIONS.md) | 5 | Palettes écologiques des biomes et visibilité des trajets. |
| [Créatures](../../litd_universe/libraries/creatures/LITD1_APPLICATIONS.md) | 4 | Bestiaire, silhouette et contextualisation culturelle. |
| [Anatomie](../../litd_universe/libraries/anatomy/LITD1_APPLICATIONS.md) | 4 | Rigs 2D, poses, morphologies et attaches. |
| [Vêtements et armures](../../litd_universe/libraries/clothing_armor/LITD1_APPLICATIONS.md) | 5 | Équipement visuel, deux orientations et cohérence de la DA. |
| [Armes, outils et objets](../../litd_universe/libraries/weapons_objects/LITD1_APPLICATIONS.md) | 4 | Silhouettes fictives, objets de décor et narration environnementale. |
| [Sons et musiques](../../litd_universe/libraries/sound_music/LITD1_APPLICATIONS.md) | 5 | Feedback de combat, ambiance des lieux et droits audio. |
| [Animations et mouvements](../../litd_universe/libraries/animation_movement/LITD1_APPLICATIONS.md) | 5 | Corps adaptables, banc rig 2D et poses originales. |
| [Effets visuels](../../litd_universe/libraries/visual_effects/LITD1_APPLICATIONS.md) | 5 | Lisibilité du combat et contrôle HUD ; aucune nouvelle affliction. |
| [Lore commun](../../litd_universe/libraries/shared_lore/LITD1_APPLICATIONS.md) | 4 | Cohérence trans-jeux, données de monde et séparation du gameplay. |
| [Symboles](../../litd_universe/libraries/symbols/LITD1_APPLICATIONS.md) | 5 | Langage visuel original, cartographie et HUD. |
| [Philosophies](../../litd_universe/libraries/philosophies/LITD1_APPLICATIONS.md) | 3 | Conflits de valeurs, institutions et dialogues. |
| [Technologies](../../litd_universe/libraries/technologies/LITD1_APPLICATIONS.md) | 4 | Cohérence des ateliers, ressources, infrastructures et échanges. |
| **Total** | **83** | **19 bibliothèques** |

## Preuves, écarts et limites

- **Preuves documentaires :** rubriques comparées aux index, renvois vers les sources et différence de fichiers vérifiée sur GitHub. Les validations de conception, les résultats techniques et les essais seulement proposés restent distincts.
- **Références gelées :** les précédents contrôles ont rejeté l’édition des index. Ce lot n’édite que les annexes dédiées, ajoute ce bilan et référence le tout dans le document maître. Le manifeste, le mécanisme de Rémanence et les autres contrôles restent inchangés.
- **Limites de la recherche :** le niveau de couverture correspond aux rubriques de premier niveau, non à chaque matériau, taxon, population, technique ou tradition mentionnés à l’intérieur. Aucun test visuel ou en jeu réalisé. L’échantillon culturel n’est pas équilibré à l’échelle mondiale.
- **Cas de non-adoption :** une carte normale 2D n’équivaut pas à tout le rendu PBR 3D ; une notice de musée n’autorise pas un réemploi de production ; une mesure de contraste en une seule scène n’est pas une certification ; une légende interne n’est pas un fait canonique.
- **Aucun fichier gelé** parmi les fichiers de ce lot. Les résultats GitHub Actions du nouveau commit restent une preuve distincte. Aucune fusion impliquée.

## Suite

1. Vérifier la CI et conserver les résultats au SHA effectivement testé.
2. Priorité utile à la production : exploiter les fiches rig, HUD, morphologies et effets dans les bancs existants quand un pilote est disponible. Ne pas traiter les 83 applications comme autant de chantiers à implémenter.
3. Compléter les sous-thèmes au fil des besoins prouvés : sources locales pour les traditions vivantes, couverture géographique du bestiaire et de l’architecture, validation en jeu des sujets techniques. Avant tout choix significatif, faire une recherche Internet et présenter les sources.
4. Si un essai produit une contre-preuve, conserver le motif et marquer le sujet à revalider ; ne pas promouvoir automatiquement une application ou un résultat.

**Avancement documentaire :** 19/19 bibliothèques et 83/83 rubriques de premier niveau enrichies. Ce décompte ne mesure ni l’exhaustivité des sous-thèmes ni l’avancement du jeu. **Avancement global LITD : à évaluer.**
