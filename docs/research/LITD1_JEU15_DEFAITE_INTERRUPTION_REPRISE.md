# JEU-15 · Défaite, interruption et reprise vues par le joueur

**Date :** 6 décembre 2026. **Statut :** recherche documentaire, recette proposée, non exécutée. **Utilité :** prioritaire une fois le retour nominal observable. **Révision inspectée :** `b89a5f13920e54144293ccd21a029dd7ef2d84dd`. Rattaché à la [bibliothèque de création de jeu vidéo](LITD1_CREATION_JEU_VIDEO_ETUDES_COMPARATIVES.md), hors index encyclopédique.

## Le résultat du stockage et le résultat pour le joueur sont deux preuves

Le [contrat de sauvegarde réconcilié](../reconstruction/SAVE_CONTRACT_RECONCILIATION_20261201.md) distingue règles et preuves techniques. Pour EC03, l'or transporté et les ressources du sac commun restent au lieu de défaite, soumis aux règles de persistance et récupération ; aucun transfert implicite au coffre. Ne pas l'étendre aux équipements ou à d'autres ressources sans leur contrat. Cette recette ne rouvre ni SQLite, ni DEV-03, ni SaveManager ; elle teste ce qu'un joueur peut constater. N'annoncer un état récupérable que s'il l'est effectivement sur le build testé.

| Cas | Précondition et action | Preuve attendue |
| --- | --- | --- |
| REP-J-01 · Retour normal | Terminer le [parcours témoin](LITD1_JEU16_RECETTE_EXPEDITION_TEMOIN.md) sans défaite, avec une conséquence déjà prise en charge. | Le joueur comprend ce qui a changé et ce qu'il peut faire ensuite ; écran et état correspondent. |
| REP-J-02 · Défaite | Profil de test où transport et coffre sont distinguables. Déclencher une défaite prévue. | Au retour, le joueur distingue ce qui est transporté, laissé sur place ou ailleurs. Vérifier EC03 sur l'état et l'affichage, sans inventer une récupération ni divulguer d'information cachée. |
| REP-J-03 · Quitter et reprendre | Sortir proprement à un point déjà pris en charge puis relancer le même build. | Relever état avant sortie et état chargé, libellé de reprise et prochaine action ; ni conséquence doublée ni promesse de reprise contredite. |
| REP-J-04 · Interruption | Seulement si un scénario isolé est déjà couvert par le laboratoire de sauvegarde : reproduire l'interruption prévue sur un profil jetable. | Save/chargement vérifiés côté test ; le joueur distingue point retrouvé, action à refaire et incertitude. Une interruption non supportée dans le build est un cas bloqué, pas une justification pour travailler sur une sauvegarde personnelle. |

Conserver pour chaque variante : SHA, identifiant du scénario, instant de référence, données factices nécessaires, état attendu par contrat, écran et état constatés, phrase spontanée et gravité. Arrêter si les états ne sont pas comparables ; séparer perte prévue, état incorrect, et état correct mal expliqué. Ne jamais corriger un écart de données par un message rassurant. Après correction, rejouer la variante et le retour nominal.

**Sources et limites :** [contrat de sauvegarde et réserves](../reconstruction/SAVE_CONTRACT_RECONCILIATION_20261201.md), [règles de persistance à vérifier dans le maître](../conception/LITD1_DOCUMENT_MAITRE.md) et [Xbox, clarté de la prochaine action](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/109). Confiance élevée sur la formulation documentaire d'EC03, inconnue sur le comportement de la build et son intelligibilité. Aucune ressource externe réutilisée, références `REFERENCE_ONLY`. Revalider si les règles de défaite, de retour ou de récupération, le point de sauvegarde ou l'interface changent.


## Addendum MIG-UNITY-01 — 31 décembre 2026

Recette fonctionnelle conservée intégralement. Pour toute nouvelle session, relever la version exacte Unity, du framework RPG et des packages, plutôt que la version Godot. Les liens vers tests Godot sont des preuves historiques uniquement ; reproduire les invariants sous Unity avant validation. Aucun essai Unity exécuté. Les critères fonctionnels et le périmètre restent inchangés.
