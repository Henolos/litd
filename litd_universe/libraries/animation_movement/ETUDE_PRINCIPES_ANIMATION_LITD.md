# ANI-05 : Animation LITD

**Date :** 4 décembre 2026. **Statut :** synthèse documentaire rédigée, transfert `experimental` non testé. **Pertinence :** rig 2D, profils gauche/droite et présentation de combat. **Confiance :** sources situées solides ; correspondances visuelles non mesurées.

## Comparaisons et conditions de transfert

Le rig découpé est un moyen de produire des poses, pas une explication automatique de la latéralité, du contact ou de l’intention. Le dossier [Rig 2D modulaire](../../../docs/research/LITD1_RIG_2D_MODULAIRE.md) documente déjà le banc et ses limites ; cette étude ne le modifie pas. Les tutoriels Godot ne qualifient pas à eux seuls le moteur du dépôt.

| Critère | Comparaison | Condition pour retenir la piste |
| --- | --- | --- |
| Pose et intention | Pièces réordonnées ou pose originale dessinée | Pose identifiée sans reprise d’une signature tierce ; identité des deux profils préservée. |
| Centre de masse et sol | Appui stable ou glissement apparent | L’œil lit le pied chargé ; aucun changement de collision. |
| Rythme et inertie | Cadence modifiée, retard graphique discret ou nul | Aucune divergence de résultat ni de déclenchement de tour. |
| Respiration et effets secondaires | Pose calme sans respiration visible ou faible mouvement local | Aucun conflit avec équipement rigide, HUD ou action suivante. |

**Épreuve de synthèse, non exécutée.** Sur deux morphologies originales et une même pièce, comparer trois poses et le retour au repos de gauche et de droite. Relever ancrage, occlusion, repère de sol, destination du regard et durée de lisibilité. Ne pas adopter une chaîne supplémentaire si elle n’améliore pas ces critères, et ne pas traiter le retournement de texture comme une solution d’uniformisation.

## Études de détail (7/7)

- [ANI-05-01 · Pose clé](ETUDE_POSE_CLE_LITD.md)
- [ANI-05-02 · centre de masse](ETUDE_CENTRE_MASSE_ANIMATION_LITD.md)
- [ANI-05-03 · rythme](ETUDE_RYTHME_ANIMATION_LITD.md)
- [ANI-05-04 · inertie](ETUDE_INERTIE_ANIMATION_LITD.md)
- [ANI-05-05 · intention](ETUDE_INTENTION_ANIMATION_LITD.md)
- [ANI-05-06 · respiration](ETUDE_RESPIRATION_ANIMATION_LITD.md)
- [ANI-05-07 · interaction au sol](ETUDE_INTERACTION_SOL_LITD.md)

## Corpus, droits et conditions d’arrêt

- [Documentation Godot sur l’animation par découpage](https://docs.godotengine.org/en/stable/tutorials/animation/cutout_animation.html)
- [Documentation Godot sur les pistes d’animation](https://docs.godotengine.org/en/stable/tutorials/animation/animation_track_types.html)
- [Documentation Godot sur AnimationTree](https://docs.godotengine.org/en/stable/tutorials/animation/animation_tree.html)
- [Données biomécaniques de marche à pas et vitesses variables](https://pmc.ncbi.nlm.nih.gov/articles/PMC9669008/)
- [Étude de la stabilité dynamique et du centre de masse](https://pubmed.ncbi.nlm.nih.gov/15519333/)

Références `REFERENCE_ONLY`, sans actif externe repris. Rouvrir sur preuve contradictoire, changement de version, d’échelle ou de règle validée. [Registre général](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md).
