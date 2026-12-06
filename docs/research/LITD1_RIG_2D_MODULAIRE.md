# Rig 2D modulaire

- **ID :** LITD1-RIG2D-01 · **Date :** 2026-12-03 · **Domaine :** animation, anatomie appliquée, équipement et Godot.
- **Niveau :** R2 · **Statut :** `experimental` · **Utilité :** prioritaire pour la préparation des combattants 2D de LITD 1.
- **Confiance :** moyenne pour la réutilisation d'animations entre silhouettes ; élevée pour les faits vérifiés dans la révision Git citée et les API documentées.
- **Systèmes concernés :** présentation du combat, profils gauche/droite, ancres d'équipement, lisibilité de l'identité et du mouvement. Aucun changement de règle de combat.

**Question.** Peut-on partager une partie du travail d'animation entre deux morphologies proches sans uniformiser les silhouettes, perdre le relief peint ou dégrader la lisibilité d'une pièce d'équipement ? La même identité visuelle doit pouvoir être présentée dans les deux orientations ; l'orientation n'est pas le camp.

**Sources primaires et preuves (consultées le 3 décembre 2026).**

- Godot, [animation découpée](https://docs.godotengine.org/en/stable/tutorials/animation/cutout_animation.html) : les pièces peuvent être animées séparément ; l'ordre de rendu peut être dissocié de leur hiérarchie. Les poses dessinées peuvent compléter le rig quand le découpage ne suffit pas.
- Godot, [squelettes 2D](https://docs.godotengine.org/en/stable/tutorials/animation/2d_skeletons.html) et [référence Sprite2D](https://docs.godotengine.org/en/stable/classes/class_sprite2d.html#class-sprite2d-property-flip-h) : la pose de repos et les points d'articulation conditionnent la déformation ; `flip_h` retourne la texture, sans traiter la latéralité anatomique, le texte ni les occlusions. Les deux tutoriels signalent que leur mise à jour pour Godot 4.7 reste à faire ; confirmer le comportement sur le moteur du projet.
- LITD, [scène du banc](https://github.com/Henolos/litd/blob/c257be2b865aff4a01dc02538a7d90f46be3112a/scenes/tests/combatant_equipment_rig_preview.tscn), [script](https://github.com/Henolos/litd/blob/c257be2b865aff4a01dc02538a7d90f46be3112a/scripts/tests/combatant_equipment_rig_preview.gd), [manifeste](https://github.com/Henolos/litd/blob/c257be2b865aff4a01dc02538a7d90f46be3112a/art/candidates/litd1_equipment_rig/equipment_manifest.json) et [contrôle CI](https://github.com/Henolos/litd/blob/c257be2b865aff4a01dc02538a7d90f46be3112a/.github/workflows/equipment-rig-integrity.yml), au commit `c257be2b865aff4a01dc02538a7d90f46be3112a`. Le banc comporte quatre panneaux Mathilde/Seth, gauche/droite, et des ancres tête/main. Il retourne les protections de tête provisoires et charge deux images distinctes pour le katana de Mathilde. Le manifeste associe ces deux images à des côtés de prise différents : cela ne fixe pas une main dominante canonique. Le workflow contrôle les PNG et lance la scène sans interface ; ce n'est pas une validation visuelle des poses.

**Comparaison et contre-preuves.** Un miroir intégral coûte peu à produire, mais inverse aussi les inscriptions et asymétries ; il n'est pas un bon témoin d'une orientation finale. Deux jeux de poses distincts offrent une liberté visuelle maximale, au prix de dessins et de contrôles supplémentaires pour les poses qui ne sont pas réutilisables (charge exacte non mesurée). Le partage par famille morphologique pourrait limiter ce coût si les articulations et le nombre de membres sont compatibles ; des proportions différentes peuvent toutefois modifier la prise, l'alignement, la flexion ou les recouvrements. Une pose dessinée localement constitue une alternative lorsque la silhouette ou un mouvement se dégrade. Aucune option n'est adoptée ici.

**Épreuve proposée dans le banc existant, non exécutée.** Employer deux silhouettes originales aux proportions différentes mais à la même topologie, dans les deux orientations, avec une pièce de tête et une pièce tenue. Comparer repos, anticipation et récupération à un témoin ajusté manuellement, au cadrage et à la taille réels de combat. Capturer les 12 combinaisons (2 silhouettes × 2 orientations × 3 poses) ; relever les reprises manuelles et le temps de préparation. Critères proposés : aucun objet détaché, aucune inversion de signe visuel ou d'inscription, aucun ordre de calques incohérent, et silhouette lisible sans perdre le relief peint. Ne retenir un partage que si la charge de préparation diminue sans écart visuel bloquant ; sinon conserver des variantes par direction ou des poses locales. Garder les références et réglages par silhouette séparés pour revenir au témoin.

**Limites, droits et revalidation.** La lecture du dépôt confirme les ancres et images chargées, pas la réutilisation de clips, le résultat en mouvement, la performance ni l'intégration à la scène réelle. Aucun asset tiers n'est importé. Documentation et illustrations externes : `REFERENCE_ONLY` ; la [licence du moteur](https://docs.godotengine.org/en/stable/about/complying_with_licenses.html) ne vaut pas autorisation sur les assets de démonstration. Les sprites du banc restent des candidats hors production. Revalider sur changement de version Godot, de topologie, de main dominante, d'ordre des couches ou au premier relevé en scène de combat.

**Relations.** `source_for` : documentation Godot et banc #668 ; `depends_on` : rendu 2D LITD, compatibilité morphologique et profils ; `tested_by` : épreuve visuelle proposée ci-dessus, pas encore réalisée. Aucun changement du Core, du canon, de la scène, des assets ni de la CI.

## Bibliothèques liées

- [Animations et mouvements](../../litd_universe/libraries/animation_movement/LITD1_APPLICATIONS.md)
- [Anatomie](../../litd_universe/libraries/anatomy/LITD1_APPLICATIONS.md)
- [Vêtements et armures](../../litd_universe/libraries/clothing_armor/LITD1_APPLICATIONS.md)

## Étude comparative complémentaire

[JEU-01 · Production artistique 2D et réemploi](LITD1_CREATION_JEU_VIDEO_ETUDES_COMPARATIVES.md#jeu-01--production-artistique-2d-et-réemploi-des-personnages) propose une épreuve de coût et de réutilisation, sans modifier le rig ni présumer d’un gain.
