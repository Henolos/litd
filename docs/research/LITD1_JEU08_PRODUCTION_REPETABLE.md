# JEU-08 · Qualification de la production répétable sur la verticale LITD

**Date :** 5 décembre 2026. **Statut :** étude documentaire et protocole d'essai non exécuté. **Utilité :** prioritaire après le premier témoin rig JEU-01 ; doit révéler le coût de produire un deuxième contenu comparable avant de multiplier les variantes. Aucune nouvelle exigence officielle, ressource intégrée, mesure ou qualification Godot. **Révision documentaire examinée :** `8203fa89e126a0349e9fbe7d98194d8dc140a3e0`.

## Deux périmètres, deux résultats

Le [document maître](../conception/LITD1_DOCUMENT_MAITRE.md) propose un témoin de qualification de rendu et de lisibilité (temple, Seth et Mathilde, deux ennemis, combat, inventaire et dix nœuds). La [porte de production PC](../PC_VERTICAL_SLICE_PRODUCTION_GATE.md) exige une boucle plus large avec un retour au Sanctuaire et des conséquences perceptibles, ainsi que des situations en plus. Le témoin réduit peut révéler un problème de fabrication sans suffire à déclarer la verticale PC prête. Aucun de ces textes n'est remplacé par le protocole. Les playtests naïfs restent régis par le [protocole existant](../PLAYTEST_5_NAIVE_TESTERS_PROTOCOL.md).

## Réutiliser les mêmes données et outils

A est le parcours témoin à réaliser une fois dans le laboratoire existant. Enregistrer référence du build, paramètres, données, versions des outils, écran, temps de fabrication manuelle et résultats, puis geler cette référence. B conserve les mêmes règles et le même parcours et remplace une seule pièce par fois dans une copie de travail ; pas de nouveau laboratoire ni de modification du Core. C, seulement si les variantes isolées passent, les assemble et refait la boucle intégrale. Un contrôle automatique ne remplace ni une vérification d'art ni un joueur qui explique ce qu'il a compris.

| Essai | Substitution dans B | À vérifier et preuve minimale |
| --- | --- | --- |
| REP-01 · Décor | Remplacer le décor d'un même nœud, sans toucher à son rôle ou à ses transitions. | Capture avant/après à cadrage constant ; silhouettes, focalisation, signal de voie et HUD lisibles ; invariant des identifiants et transitions. Le test existant de consultation de carte ne mesure pas l'image. |
| REP-02 · Rencontre | Substituer une rencontre comparable avec des comportements déjà définis. | Rejouer ciblage, ordre de tour, fin de combat puis retour ; documenter toute exception de règle ou d'état. Une modification de contrat arrête l'essai, elle ne devient pas un coût normal à moyenner. |
| REP-03 · Équipement | Remplacer une pièce compatible, sans nouveau slot ni règle. | Contrôler les deux profils, l'attache pendant le mouvement et le contact apparent en capture. [Le rig JEU-01](LITD1_JEU01_PROTOCOLE_RIG_2D.md) distingue vérification de structure et contact visible. Le workflow d'intégrité existant n'est pas une preuve de contact. |
| REP-04 · Journal | Substituer une phrase qui conserve la même fonction et le même statut de révélation. | Vérifier le moment d'affichage, la stabilité de l'identifiant et la lisibilité par rapport à A ; réutiliser LOC-05 et LOC-08 de [JEU-04](LITD1_JEU04_RECETTE_LOCALISATION.md). Pas de changement de canon ni de langue cible. |
| REP-05 · Assemblage et retour | Combiner les quatre variantes admises, repartir du même état et refaire le parcours jusqu'au retour. | Comparer les contrats traversés, la conséquence persistante et l'état de reprise plutôt que l'identité de toutes les valeurs. Le retour doit être observable en jeu, pas déduit d'un test isolé de carte. |

## Mesures et point d'arrêt

Pour chaque substitution, distinguer création, import, réglage, contrôle, correction et reprise ; séparer temps actif et durée d'attente. Consigner le nombre de retouches et les fichiers touchés (données, scène, règles, outillage), le correctif le plus coûteux et la reproductibilité par une seconde personne sur un état frais. Ne pas mélanger le coût initial d'un outil et celui d'une variante. Ne pas généraliser à partir d'une seule seconde zone.

Proposition : si une substitution de contenu exige une exception au contrat, une modification du Core, une validation parallèle ou un retour non vérifiable, documenter le goulot et suspendre la répétition de cette famille. Ne pas supprimer un contrôle pour obtenir un succès. Si C fonctionne et que les autres preuves sont disponibles, le résultat est « répétabilité observée sur cet exemplaire », pas « gate PC validé ».

En cas d'écart visuel ou de fluidité, faire d'abord un diagnostic dans le profileur Godot sur un même matériel et des conditions identiques. Enregistrer les temps d'image et le contexte du pic, en distinguant outil de diagnostic et mesures représentatives d'un export de jeu. Aucun budget de performance ni critère d'achat/migration n'est fixé ici.

## Sources et limites

- [Retour de conception de Matthew Davis pour Subset Games](https://www.gdcvault.com/play/1025772/) : la présentation retrace les itérations et les coupes, des premières esquisses à l'équilibrage ; elle ne fournit ni temps de production LITD ni preuve de répétabilité.
- [Godot 4.7, panneau de débogage et Visual Profiler](https://docs.godotengine.org/en/4.7/tutorials/scripting/debug/debugger_panel.html) : utile à localiser les coûts CPU/GPU, pas une mesure de temps de fabrication ni un verdict de release.
- [Test de consultation de carte](../../tests/godot/test_map_playtest_headless.gd), [workflow d'intégrité des équipements](../../.github/workflows/equipment-rig-integrity.yml) et [rectificatifs des règles dans le maître](../conception/LITD1_DOCUMENT_MAITRE.md) : pièces de preuve internes à consulter, non exécutées pour cette étude.
- Confiance élevée sur les références et la distinction des deux périmètres, moyenne sur le transfert, inconnue sur la répétabilité réelle. Sources externes `REFERENCE_ONLY`, aucun actif ni licence acquis. Revalider après changement de scène, d'outil d'import, de rig, de règle du retour ou de machine cible.
