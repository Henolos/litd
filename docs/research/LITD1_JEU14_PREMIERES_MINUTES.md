# JEU-14 · Les premières minutes sans aide

**Date :** 6 décembre 2026. **Statut :** recherche documentaire, recette proposée, non exécutée. **Utilité :** prioritaire après disponibilité du parcours témoin. **Révision inspectée :** `b89a5f13920e54144293ccd21a029dd7ef2d84dd`. Rattaché à la [bibliothèque de création de jeu vidéo](LITD1_CREATION_JEU_VIDEO_ETUDES_COMPARATIVES.md), hors index encyclopédique.

## Mesurer un enchaînement, pas réécrire le tutoriel

Partir du même début que [JEU-16](LITD1_JEU16_RECETTE_EXPEDITION_TEMOIN.md), avec le français de référence et le périphérique déclaré. Sur un profil neuf, laisser la personne jouer sans expliquer les règles ni montrer les commandes. Dix minutes sont une fenêtre d'observation proposée, pas un temps maximum pour réussir. À un arrêt naturel, demander « Qu'est-ce que tu essaies de faire maintenant ? » plutôt que souffler le prochain bouton. L'observateur ne change pas la partie. Le [protocole des cinq playtests](../PLAYTEST_5_NAIVE_TESTERS_PROTOCOL.md) garde la primauté s'il encadre la session.

| Cas | Observation | Contre-épreuve |
| --- | --- | --- |
| DEB-01 · Objectif | Sans aide extérieure, le joueur décrit en ses mots le prochain objectif et localise où agir. | Il répète le texte sans pouvoir indiquer un point de départ. |
| DEB-02 · Préparation | Le joueur trouve le groupe, distingue une préparation proposée d'une obligation et sait comment partir. | Il change un équipement par hasard, ou confond inspection et engagement. |
| DEB-03 · Carte | Le joueur retrouve sa position, montre un chemin disponible et explique la différence entre consulter et se déplacer. | Il prend une voie décorative ou une action de fermeture pour un déplacement. |
| DEB-04 · Premier tour | Il identifie le combattant actif, choisit une cible disponible, décrit un retour du jeu et distingue information cachée de commande invalide. | Une réussite au hasard ne compte pas comme compréhension. Réutiliser [JEU-02/05](LITD1_JEU02_JEU05_RECETTE_HUD_CARTE.md). |

Consigner le premier blocage, son heure, la première action erronée, la réponse spontanée, les demandes d'aide et l'état de jeu. Décrire ce qui a résolu le blocage, pas seulement la durée totale. Si plusieurs lecteurs butent au même endroit, essayer d'abord de clarifier l'indice déjà affiché avant de proposer un tutoriel séparé. Rejouer ensuite sur un nouveau lecteur quand possible : un joueur qui connaît la solution ne mesure pas le même effet. Garder indisponibles les informations censées rester cachées.

**Sources et limites :** [Xbox, clarté des objectifs](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/109) : référence pour rendre le prochain objectif retrouvable ; ne commande ni flèche permanente ni chronomètre. [JEU-04](LITD1_JEU04_RECETTE_LOCALISATION.md) ne s'ajoute qu'après un nominal lisible : les textes longs sont une contre-épreuve, pas la référence de départ. Confiance élevée sur la méthode décrite, inconnue sur son résultat LITD. `REFERENCE_ONLY`, aucune ressource tierce réutilisée. Revalider si l'ouverture, les entrées, la carte ou le HUD changent.


## Addendum MIG-UNITY-01 — 31 décembre 2026

Recette fonctionnelle conservée intégralement. Pour toute nouvelle session, relever la version exacte Unity, du framework RPG et des packages, plutôt que la version Godot. Les liens vers tests Godot sont des preuves historiques uniquement ; reproduire les invariants sous Unity avant validation. Aucun essai Unity exécuté. Les critères fonctionnels et le périmètre restent inchangés.
