# LITD 1 · bilan de couverture de l’index des bibliothèques

5 décembre 2026 · [PR unique #688](https://github.com/Henolos/litd/pull/688), hors fusion. Audit documentaire à la révision `7966bec9e79a99c565925a1b029676ddf959cfc2`, avant le rapprochement final du catalogue Technologies. Le [registre](LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) reste le point d’entrée pour les études et leur statut.

| Bibliothèque | Rubriques d’index | Sous-thèmes indexés avec lien d’étude |
| --- | ---: | ---: |
| Références artistiques (ART) | 4 | 91 / 91 |
| Cultures et architectures (ARC) | 5 | 68 / 68 |
| Sculptures (SCU) | 4 | 58 / 58 |
| Peintures (PEI) | 4 | 58 / 58 |
| Mosaïques et dessins (MOS) | 4 | 50 / 50 |
| Matériaux et textures (MAT) | 4 | 68 / 68 |
| Environnements (ENV) | 5 | 60 / 60 |
| Végétation (VEG) | 5 | 48 / 48 |
| Créatures (CRE) | 4 | 44 / 44 |
| Anatomie (ANA) | 4 | 50 / 50 |
| Vêtements et armures (VET) | 5 | 53 / 53 |
| Armes et objets (OBJ) | 4 | 49 / 49 |
| Sons et musiques (SON) | 5 | 58 / 58 |
| Animations et mouvements (ANI) | 5 | 58 / 58 |
| Effets visuels (VFX) | 5 | 49 / 49 |
| Univers et lore commun (LOR) | 4 | 37 / 37 |
| Symboles (SYM) | 5 | 57 / 57 |
| Philosophies (PHI) | 3 | 43 / 43 |
| Technologies (TEC) | 4 | 38 / 38 |
| Total | **83** | **1 037 / 1 037** |

## Preuves et méthode

1. Recompter les 19 fichiers `ENCYCLOPEDIC_INDEX_V2.md` à la révision citée. **83 rubriques** réellement présentes ; correspondance ligne à ligne avec les 19 lignes du registre.
2. Recompter **1 037 occurrences** dans le registre, en conservant les répétitions interdomaines. Vérifier leurs 1 037 liens de fiche dans la liste paginée des fichiers de la PR ; aucun absent.
3. Vérifier les **83 identifiants de synthèse** annoncés et leur correspondance avec les identifiants de thème des fiches ; 83 destinations documentaires présentes. Le rapprochement hors index n’est pas ajouté à ces chiffres.

## Écarts et limites

- La demande initiale comptait **87 thèmes**. La recomposition des index confirme **83 rubriques**, sans témoin permettant d’identifier quatre rubriques distinctes en plus. Ne pas inventer de titres, compter des doublons ou transformer quatre compléments en rubriques fictives pour fermer cet écart.
- Ce décompte vérifie couverture et présence des études, pas leur exhaustivité universelle ni une validation dans le jeu. Les essais proposés restent non exécutés. Pour les sujets sensibles, les études demeurent au périmètre historique, visuel ou patrimonial documenté.
- [Créatures : compléments](../../litd_universe/libraries/creatures/SUIVI_COMPLEMENTS_CREATURES.md) : 60 dossiers déjà répertoriés à la révision d’audit ; familles spécialisées, habitats et variantes mythologiques restent ouverts hors index. Tests et décisions en jeu à qualifier dans leurs chantiers propres, sans modifier la PR principale ni le Core.

## Contrôle de réconciliation du 5 décembre 2026

Révision contrôlée : `807f99d6eecd8a8cbea0664be9fb2ed9f9eac564`. Recompte des 19 index, des identifiants du registre et de leurs destinations dans la liste paginée de la PR : **83 rubriques avec synthèse, 83 renvois valides ; 1 037 occurrences détaillées, identifiants et renvois présents**. Parmi ces occurrences, 12 gardent explicitement le libellé de périmètre historique ou visuel limité. À cette révision, 11 contrôles GitHub ont réussi et `quality-full` n’a pas été exécuté, conformément à sa condition. Ce constat ne vaut pas contrôle du commit qui ajoute ce bilan.

Le README des bibliothèques, l’index encyclopédique maître et le catalogue de connaissances n’identifient pas de jeu canonique de 87 rubriques. L’écart de quatre est un **écart de périmètre non attribué**, pas quatre lacunes nommées. Il ne sera rouvert qu’avec les intitulés ou un inventaire de référence distinct qui permet leur rapprochement.

### Accès aux 19 bilans locaux

Les renvois ci-dessous étaient présents et lisibles à la révision contrôlée. Ils couvrent le traitement des mentions hors index : étude propre, rattachement explicite, contexte, ou exclusion justifiée. Leurs unités ne sont pas homogènes : ne pas sommer dossiers, mentions rapprochées et propositions en un total officiel.

- [anatomy](../../litd_universe/libraries/anatomy/BILAN_RECONCILIATION_ANATOMIE.md)
- [animation_movement](../../litd_universe/libraries/animation_movement/BILAN_RECONCILIATION_ANIMATIONS.md)
- [artistic_references](../../litd_universe/libraries/artistic_references/BILAN_RECONCILIATION_REFERENCES_ARTISTIQUES.md)
- [clothing_armor](../../litd_universe/libraries/clothing_armor/BILAN_RECONCILIATION_VETEMENTS.md)
- [creatures](../../litd_universe/libraries/creatures/SUIVI_COMPLEMENTS_CREATURES.md)
- [cultures_architecture](../../litd_universe/libraries/cultures_architecture/BILAN_RECONCILIATION_ARCHITECTURES.md)
- [environments](../../litd_universe/libraries/environments/BILAN_RECONCILIATION_ENVIRONNEMENTS.md)
- [materials_textures](../../litd_universe/libraries/materials_textures/BILAN_RECONCILIATION_MATERIAUX.md)
- [mosaics_drawings](../../litd_universe/libraries/mosaics_drawings/BILAN_RECONCILIATION_MOSAIQUES_DESSINS.md)
- [paintings](../../litd_universe/libraries/paintings/BILAN_ETUDES_PEINTURES.md)
- [philosophies](../../litd_universe/libraries/philosophies/BILAN_RECONCILIATION_PHILOSOPHIES.md)
- [sculptures](../../litd_universe/libraries/sculptures/BILAN_RECONCILIATION_SCULPTURES.md)
- [shared_lore](../../litd_universe/libraries/shared_lore/BILAN_RECONCILIATION_LORE_COMMUN.md)
- [sound_music](../../litd_universe/libraries/sound_music/BILAN_RECONCILIATION_SONS_MUSIQUES.md)
- [symbols](../../litd_universe/libraries/symbols/BILAN_RECONCILIATION_SYMBOLES.md)
- [technologies](../../litd_universe/libraries/technologies/BILAN_RECONCILIATION_TECHNOLOGIES.md)
- [vegetation](../../litd_universe/libraries/vegetation/BILAN_RECONCILIATION_VEGETATION.md)
- [visual_effects](../../litd_universe/libraries/visual_effects/BILAN_RECONCILIATION_EFFETS_VISUELS.md)
- [weapons_objects](../../litd_universe/libraries/weapons_objects/BILAN_RECONCILIATION_ARMES_OBJETS.md)

### Frontière du lot

- **Créatures : 133 identifiants complémentaires uniques** vérifiés, sans doublon ni saut dans les trois séries : 51 vivant, 25 fossiles, 57 mythologie. La [matrice](../../litd_universe/libraries/creatures/MATRICE_STATUTS_COMPLEMENTS_CREATURES.md) distingue les cas étudiés, contextes seuls et sujets à réexaminer sous condition déterminée.
- **Documentation seulement.** Aucune décision sur la production ni expérimentation en jeu ne découle de ce bilan. Les limites des recherches et l’originalité LITD priment sur l’accumulation de variantes. Les suites relèvent des nouveaux besoins du jeu, corrections de sources ou demandes de périmètre explicitement identifiées.
- **Clôture du lot sous réserve** des contrôles du commit de consolidation. Ne pas en déduire la fusion, une validation humaine ou la fin du mandat d’entretien.
