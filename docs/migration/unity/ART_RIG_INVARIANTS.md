# ART-2D — transfert historique vers Unity
Source #690 6444de2e149ebd7287f3238fa28be21d1a24d12d ; scripts archivés historical/scripts/tests/art_3d_mannequin.gd.txt et combatant_equipment_rig_preview.gd.txt. Lecture statique, aucun run retourné pour ce SHA lors du contrôle. Aucun verdict d'exécution.

| ID | Contrôle historique | Recette cible |
|---|---|---|
| AR01 | Seth et Mathilde, gauche/droite, quatre rigs, 16 os chacun | Vérifier les deux orientations BOU-D17 ; 16 os est une fixture, pas une contrainte de production |
| AR02 | Rotation épaule, deux jambes et bras arrière déplace les extrémités | Vérifier hiérarchie et articulations des quatre membres |
| AR03 | idle, attack_light, attack_heavy, guard, dodge, hit, death, tactical_step | Vérifier huit clips historiques et mutualisation entre corps compatibles ; liste non exhaustive |
| AR04 | Rotation de six segments à mi-clip | Vérifier mouvement effectif, poses, transitions et déformations ; seuils historiques non normatifs |
| AR05 | Katana gauche/droite, retrait et remise | Vérifier orientation, main et ancrage pendant mouvement |
| AR06 | Casque retiré/remis pendant chaque clip, transform local conservé | Vérifier cycle équipement sans dérive ni réinitialisation de pose |
| AR07 | Proxy 3D : 16 os, épée/casque et armor/gloves/leggings/boots/necklace/rings, huit clips à quatre pistes | Référence comparative seulement ; ne pas substituer 3D à option 2D modulaire validée |
| AR08 | Ordre visuel torso/coat/arm/hand/headgear | Vérifier occlusion et lisibilité des deux profils, sans imposer les z-index Godot |

## Réserves
Les tests de textures ne démontrent pas un inventaire métier, les mouvements ne démontrent pas un maillage déformable, ni la qualité visuelle. Corps modulaires réels, compatibilité morphologique, partage effectif des clips, tous équipements, performances, validation humaine et BOU-D22 (animation sans modification de résolution logique) restent à qualifier. Les chemins des quatre textures candidates restent dans le script source ; leur disponibilité sur main et licences non vérifiées ici. Pas de nouveau choix de pipeline, pas de réouverture du laboratoire Godot. Qualification Unity NOT_RUN. Recherche Internet avant prochain choix important.
