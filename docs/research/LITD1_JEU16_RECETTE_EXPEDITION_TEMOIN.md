# JEU-16 · Recette de l’expédition témoin

**Date :** 6 décembre 2026. **Statut :** recherche documentaire, recette proposée, non exécutée. **Utilité :** prioritaire pour réunir les preuves de la première boucle. **Révision inspectée :** `b89a5f13920e54144293ccd21a029dd7ef2d84dd`. Rattaché à la [bibliothèque de création de jeu vidéo](LITD1_CREATION_JEU_VIDEO_ETUDES_COMPARATIVES.md), hors index encyclopédique.

## Ce que cette fiche valide, et ce qu'elle ne valide pas

Un parcours dans une même version jouable, de la préparation jusqu'au retour avec conséquence perceptible. Le [document maître](../conception/LITD1_DOCUMENT_MAITRE.md) propose un témoin réduit (temple, Seth, Mathilde, deux ennemis, carte à dix nœuds). Commencer sur le plus court chemin déjà disponible dans le laboratoire ; si le personnage, la transition ou le retour n'y existent pas, noter « non disponible », sans assembler des preuves issues de builds différents. Ce témoin ne remplace ni la [porte de production PC](../PC_VERTICAL_SLICE_PRODUCTION_GATE.md), qui exige plus de variété et un retour au Sanctuaire, ni [les cinq playtests existants](../PLAYTEST_5_NAIVE_TESTERS_PROTOCOL.md). Il n'autorise aucun nouveau système, modification de règles ou choix de moteur.

## Fiche de session

Avant le départ : SHA du build exporté, plateforme et périphérique, version de Godot, profil de sauvegarde isolé, données et état de départ, seed uniquement si elle est déjà contrôlable, observateur et méthode de capture. Pour chaque ligne, noter `observé / échoué / bloqué / non applicable`, ajouter référence de capture ou de journal et la réponse réelle du joueur. Un prérequis absent est « bloqué », pas « non applicable » ; ce dernier est réservé aux cas facultatifs qui ne concernent pas ce parcours.

| Étape | Ce que le joueur doit comprendre ou faire | Preuve et stop |
| --- | --- | --- |
| EXP-01 · Préparer | Identifier le groupe et le point de départ ; faire ou vérifier un choix de préparation déjà disponible. | Capture et action ; [JEU-14](LITD1_JEU14_PREMIERES_MINUTES.md). Stop si partir exige une commande de développeur. |
| EXP-02 · Se déplacer | Distinguer nœud accessible, position actuelle et vue consultative. Aller au nœud autorisé. | Captures et états avant/après ; [JEU-02/05](LITD1_JEU02_JEU05_RECETTE_HUD_CARTE.md). Le [test de carte](../../tests/godot/test_map_playtest_headless.gd) couvre une partie de l'invariant, pas la lecture ni la boucle entière. |
| EXP-03 · Combattre | Identifier le combattant actif, choisir une cible valide et lire l'issue de l'action. | Une action et sa trace ; la lisibilité ne s'infère pas d'un succès automatique. Stop si la rencontre ne peut pas se terminer normalement. |
| EXP-04 · Clore la rencontre | Distinguer victoire de combat et fin d'expédition ; comprendre le prochain choix sans divulgation. | État de fin, écran et choix tenté ; [JEU-09 à 13](LITD1_JEU09_JEU13_NARRATION_MISE_EN_SCENE_SON.md) pour le passage de scène et la restitution des commandes. |
| EXP-05 · Revenir | Revenir normalement au point de retour prévu et reconnaître une conséquence effectivement appliquée. | Comparer état initial, résultat et écran du retour ; si aucun changement persistant ne peut être démontré, ne pas qualifier la boucle. |
| EXP-06 · Rejouer | Depuis un profil témoin équivalent, vérifier le chemin nominal une seconde fois. Tester à part défaite et reprise. | Ne pas mélanger preuves nominales et anomalies : [JEU-15](LITD1_JEU15_DEFAITE_INTERRUPTION_REPRISE.md). Pour un premier essai, ne modifier ni équipement ni décor ; les substitutions relèvent de [JEU-08](LITD1_JEU08_PRODUCTION_REPETABLE.md). |

**Clôture proposée :** une même session avec preuves pour EXP-01 à EXP-05 et reproduction du nominal sur EXP-06 ; noter où et pourquoi ça bloque sinon. Catégoriser la première rupture : intégration, règle, interface ou preuve manquante. Une vidéo assemblée, des tests isolés ou une CI verte ne remplacent pas ce résultat. Les cas complémentaires restent expérimentaux. La [procédure de playtest existante](../veilleurs/FIRST_PLAYTEST_RUNBOOK.md) peut aider à préparer la build, après confirmation qu'elle correspond au périmètre et à la plateforme retenus.

**Sources et limites :** [Subset Games, retour sur les itérations d'Into the Breach](https://www.gdcvault.com/play/1025772/) : l'itération sur un petit témoin informe la méthode, sans fournir de preuve ni de durée pour LITD. Confiance élevée sur les références présentes, moyenne sur le transfert, inconnue sur la boucle en jeu. Sources externes `REFERENCE_ONLY`, aucun contenu repris. Revalider après changement de scène, de contrat de retour, de build cible ou de protocole.


## Addendum MIG-UNITY-01 — 31 décembre 2026

Recette fonctionnelle conservée intégralement. Pour toute nouvelle session, relever la version exacte Unity, du framework RPG et des packages, plutôt que la version Godot. Les liens vers tests Godot sont des preuves historiques uniquement ; reproduire les invariants sous Unity avant validation. Aucun essai Unity exécuté. Les critères fonctionnels et le périmètre restent inchangés.
