# LITD 1 · études comparatives de création de jeux vidéo

**Date :** 5 décembre 2026. **Statut :** études documentaires et propositions d'épreuves, non exécutées. **Rattachement :** [Bibliothèque de création de jeu vidéo](BIBLIOTHEQUE_CREATION_JEU_VIDEO.md), en complément des sections 4 à 14 ; [inventaire des jeux](GAME_STUDIES_INVENTORY_2026-10-03.md) pour l'historique ; [bilan des 19 bibliothèques](LITD1_BILAN_COUVERTURE_INDEX_BIBLIOTHEQUES.md) pour les études de référence. Annexe de travail, pas une nouvelle bibliothèque. Ces thèmes ne font pas partie des 83 rubriques recensées et ne résolvent pas l'écart historique avec le chiffre de 87.

## Corpus et méthode

| Jeu ou équipe | Témoin de première main | Ce qu'il est pertinent de comparer | Ce qui ne se déduit pas |
| --- | --- | --- | --- |
| Darkest Dungeon | [Postmortem de Tyler Sigman](https://www.gdcvault.com/play/1023435/Darkest-Dungeon-A-Design) et [direction créative de Chris Bourassa](https://gdcvault.com/play/1023424/A-Torch-in-the-Dark) | Pression sur plusieurs combats et cohérence entre image, son et règles | Valeurs, courbes, coûts de production ou systèmes à importer |
| Darkest Dungeon II | [Retour de Marielle Fox sur le passage à des environnements 3D](https://gdcvault.com/play/1034192/Facing-Our-Failures-Creating-3D) | Coût et portée d'un changement de représentation ; sélection de tests à conserver | Supériorité de la 3D, compatibilité des assets ni gain mesuré pour LITD |
| No Rest for the Wicked | [Présentation de Moon Studios](https://norestforthewicked.com/news/introducing-no-rest-for-the-wicked) et [entretien direct avec l'équipe technique et artistique](https://80.lv/articles/interview-inside-the-tech-and-artistic-inspirations-of-no-rest-for-the-wicked-from-moon-studios) | Hiérarchie picturale, rapports forme/lumière, différence entre temps de jeu et mise en scène narrative | Transposition de l'isométrie, des outils, du combat en temps réel ou du budget du studio |
| Into the Breach | [Présentation de Subset Games](https://www.subsetgames.com/itb.html) et [postmortem de Matthew Davis](https://www.gdcvault.com/play/1025772/) | Ordre de lecture, anticipation des effets déjà publics, interaction entre règles et interface | Nécessité de dévoiler toutes les intentions dans LITD ou de passer à une grille |
| Slay the Spire | [Retour d'Anthony Giovannetti sur les métriques](https://www.gdcvault.com/play/1025731) | Séparer fréquence de choix, performance et conditions d'observation | Causalité à partir de corrélations, import de cartes ou de récompenses |
| Battle Brothers | [Carnet de développement de la carte stratégique](https://battlebrothersgame.com/strategic-worldmap/) | Lisibilité de la préparation, des ressources et des décisions avant et après un engagement | Copie de la simulation du monde ou preuve que toutes les fonctionnalités annoncées ont été livrées |
| Shattered Pixel Dungeon | [Dépôt publié par le développeur](https://github.com/00-evan/shattered-pixel-dungeon) | Distinguer diversité de lieux et garantie de parcours vérifiable | Preuve de la jouabilité d'une carte LITD, copie de code ou compatibilité de licences |

Confiance élevée sur les constats attribués aux auteurs et les fonctionnalités explicitement documentées ; moyenne sur les rapprochements ; inconnue sur les effets ou gains pour LITD tant que les épreuves ne sont pas exécutées. Les annonces, conférences, docs de moteur et observations de développement n'ont pas la même valeur de preuve. Pas de reproduction de mécaniques signature, de code, d'actifs ni d'éléments de culture vivante. Sources `REFERENCE_ONLY`.

## JEU-01 · Production artistique 2D et réemploi des personnages

[Protocole comparatif du rig 2D et du réemploi](LITD1_JEU01_PROTOCOLE_RIG_2D.md) : inventaire des preuves, échantillon et grille de relevé ; non exécuté.

**Utilité : prioritaire.** Approfondit les sections 4–5 et le [rig 2D modulaire](LITD1_RIG_2D_MODULAIRE.md). Red Hook a décrit l'emploi de Spine pour le premier jeu dans un [entretien donnant la parole aux créateurs](https://www.gamedeveloper.com/audio/road-to-the-igf-red-hook-studios-i-darkest-dungeon-i-) ; le retour sur le deuxième jeu est un contrepoint : changer le support change le travail artistique et le flux de production. La [documentation Skeleton2D](https://docs.godotengine.org/en/stable/tutorials/animation/2d_skeletons.html) et les [runtimes Spine](https://esotericsoftware.com/spine-runtimes/) attestent des capacités documentées, pas du coût de mise en œuvre pour LITD.

**Question et sujets :** profils gauche/droite, hiérarchie des os, points d'attache et contact visuel, ordre des calques, transitions, silhouette des corps réutilisables, coût d'une correction. Ne pas imposer un gabarit humain à une créature dont les appuis sont différents, ni confondre contact visible et coïncidence de marqueurs.

**Épreuve proposée :** dans le laboratoire existant, Seth, Mathilde et une créature choisie dans le bestiaire ; pose neutre, préparation, impact fictif, récupération et réaction ; profils gauche et droit ; équipement de série et échange de deux pièces compatibles. Garder mêmes planches sources et cadrage pour comparer un corps réutilisé à un cas dédié. Relever minutes actives par étape, nombre de retouches et d'attaches rompues, animations réutilisées sans perte de lecture, lisibilité de l'équipement et des silhouettes. Ne pas comparer des outils avant d'avoir la même vignette rendue et les mêmes critères. Si le transfert multiplie les corrections ou contredit la lecture du rôle, garder un gabarit distinct. Aucun choix de moteur, achat ou intégration.

**Renvois :** [Animation LITD](../../litd_universe/libraries/animation_movement/ETUDE_PRINCIPES_ANIMATION_LITD.md), [locomotion comparée](../../litd_universe/libraries/anatomy/ETUDE_LOCOMOTION_COMPAREE.md) et [variables du vêtement](../../litd_universe/libraries/clothing_armor/ETUDE_VARIABLES_VETEMENT.md).

## JEU-02 · Apprendre et lire le combat sans changer ses règles

**Utilité : prioritaire.** Étend la [lisibilité du HUD](LITD1_LISIBILITE_HUD_COMBAT.md) à la Guilde, la carte, le premier combat et le retour. Subset Games rend les intentions ennemies visibles dans son propre contrat ; LITD doit rendre compréhensible **ce qu'il décide déjà de montrer** et laisser l'inconnu clairement marqué comme tel. Les [Xbox Accessibility Guidelines](https://learn.microsoft.com/gaming/accessibility/guidelines) distinguent notamment les canaux visuel et audio et la navigation. Muter le son ou neutraliser la couleur sert à détecter une dépendance ; cela ne remplace pas des essais avec des personnes concernées.

**Sujets :** cible valide, rang actif, ordre des événements, blocage et immunité, différence entre prévision et résultat, transition vers les conséquences d'une extraction. Garder les termes des afflictions validés et ne pas ajouter d'informations de simulation non autorisées.

**Épreuve proposée :** compléter le [protocole des cinq lecteurs naïfs](../PLAYTEST_5_NAIVE_TESTERS_PROTOCOL.md). Une version de référence et une version ne modifiant qu'un indice ; écran de bureau et petit écran, variante sans son puis variante sans dépendance à la couleur. Relever le premier blocage, la confusion entre cible et décoration, et la compréhension de l'effet avant puis après l'action. Seuil exploratoire : quatre lecteurs sur cinq comprennent le signal visé sans aide ; consigner tout échec critique même si le seuil est atteint. Aucun score d'accessibilité générale déduit.

**Renvois :** [symboles LITD](../../litd_universe/libraries/symbols/ETUDE_SYSTEMES_SYMBOLIQUES_LITD.md), [ambiances](../../litd_universe/libraries/sound_music/ETUDE_AMBIANCES_MONDE.md), [effets fantastiques](../../litd_universe/libraries/visual_effects/ETUDE_FANTASTIQUE_LITD_VFX.md).

## JEU-03 · Pression, récompenses et économie de la boucle Guilde–expédition

**Utilité : prioritaire.** Le [benchmark existant](ROGUELIKE_DUNGEON_CRAWLER_BENCHMARK.md) compare déjà des boucles de tension. Ajout : distinguer la décision locale du coût cumulé sur plusieurs sorties. Le postmortem de Red Hook lie plusieurs couches de pression ; Mega Crit montre l'intérêt des mesures pendant l'itération ; le carnet d'Overhype isole la phase de préparation. Aucun ne donne les probabilités ou valeurs adaptées au jeu.

**Sujets :** continuer ou rentrer, poids relatif du repos et du butin, dynamique de rattrapage, composition d'équipe, option dominante selon progression. Distinguer choix offert, choix pris et conséquence observée. La fréquence brute ne mesure ni préférence nette ni causalité ; sélectionner un choix parmi deux options déjà favorables fausse la lecture.

**Épreuve proposée :** sur le laboratoire de gameplay existant, employer trois politiques simulées de décision fictive (prudente, intermédiaire, poursuivant l'objectif) sur les mêmes seeds et états initiaux. Consigner, par bloc de progression, abondance des occasions, taux de choix, état au retour, médiane et dispersion du gain net, pertes de ressources et transitions impossibles. Jouer ensuite quelques cas dont les mesures divergent pour distinguer règle, présentation et biais d'échantillon. Signal d'enquête : une politique domine tous les autres résultats au fil des états comparables ; cela ne déclenche pas automatiquement un rééquilibrage. Préserver les règles de retour et de persistance déjà validées.

## JEU-04 · Localisation du combat, du journal et du lore

**Recette associée :** [JEU-04, localisation du HUD, de la carte et du journal](LITD1_JEU04_RECETTE_LOCALISATION.md) : huit cas proposés, non exécutés.

**Utilité : pertinente en préproduction.** Approfondit la section 13. La [documentation d'internationalisation de Godot](https://docs.godotengine.org/en/stable/tutorials/i18n/internationalizing_games.html) documente la pseudolocalisation et le traitement des textes. Le [retour de Mega Crit sur la diffusion](https://www.gdcvault.com/play/1026463/) cite l'internationalisation parmi plusieurs facteurs ; il n'isole pas son effet.

**Sujets :** identifiants stables de jeu séparés des traductions, accords et pluriels, variables non concaténées, glossaire d'afflictions, termes du lore vs termes d'interface, police de secours et test des textes longs. La longueur simulée ne valide ni une langue, ni la traduction, ni la direction du texte. Le profil de combat ne doit pas s'inverser parce que l'interface d'une langue est en miroir.

**Épreuve proposée :** prendre une sortie complète, relever chaînes non traduisibles, débordements, glyphes manquants et variables incorrectes. Échantillon minimal : une mention de cible, un message d'immunité, un nombre variable, un objet à nom long, une entrée de journal avec statut de récit, un bouton d'extraction. Corriger d'abord tout cas où la traduction modifie le sens ou le choix de jeu, avant d'étendre la couverture. Aucun choix de langues ni mise en production.

**Renvois :** [registres du lore](../../litd_universe/libraries/shared_lore/ETUDE_REGISTRES_LORE.md) et [séparation entre jeux](../../litd_universe/libraries/shared_lore/ETUDE_SEPARATION_LORE_JEUX.md).

## JEU-05 · Carte à nœuds : variété utile, contrat de parcours et indices

**Utilité : pertinente.** Shattered Pixel Dungeon atteste qu'une diversité de salles peut coexister avec une structure de régions ; Battle Brothers fournit un contrepoint de carte stratégique, pas un modèle à reproduire. Pour LITD, le nombre de variantes importe moins que leur effet sur les choix. Ne pas rouvrir la qualification mondiale ou créer un nouveau générateur sans défaut démontré.

**Sujets et épreuve proposée :** dans le test existant, prendre des cas fixes : chemin unique lisible, bifurcation, impasse volontaire, état sans retour possible seulement si prévu par le contrat. Sur les mêmes cartes, distinguer la forme graphique, le type de nœud, la possibilité réelle d'y aller et la préservation des états après consultation. Exiger zéro écart entre état initial et état après consultation lorsque le contrat n'autorise aucun changement ; mesurer séparément l'orientation des lecteurs et leur interprétation des risques. N'utiliser des différences de décor comme indice que si le lecteur ne les confond pas avec de nouvelles liaisons.

**Renvois :** [reliefs](../../litd_universe/libraries/environments/ETUDE_RELIEFS.md), [lecture architecturale LITD](../../litd_universe/libraries/cultures_architecture/ETUDE_LECTURE_ARCHITECTURE_LITD.md), [récit environnemental par les objets](../../litd_universe/libraries/weapons_objects/ETUDE_RECIT_ENVIRONNEMENTAL_OBJ.md).

## JEU-06 · Direction picturale : faire cohabiter profondeur, silhouettes et HUD

**Utilité : pertinente.** Moon Studios décrit une intention picturale, et Red Hook explique pourquoi une direction créative commune aide à arbitrer les coupes. Le retour sur la transition 2D–3D confronte la séduisante idée d'un volume uniforme au coût de production des environnements. LITD garde sa base sino-gothico-dark fantasy ; la profondeur d'un écran illustré ne fixe pas le moteur et n'autorise aucun emprunt de motif.

**Sujets et épreuve proposée :** tester dans une vue fixe un fond peint et une variante à profondeur suggérée par séparation des masses ou lumière discrète ; conserver silhouettes, effets et HUD identiques. Mesurer identification du combattant actif et de l'élément interactif, lisibilité en niveaux de gris et stabilité du contour pendant une réaction. Si le décor rivalise avec une cible ou si le gain d'ambiance exige des assets impossibles à reproduire dans les régions suivantes, revenir à la version plus simple. Ne pas confondre style visuel, technique de rendu et fonction de jeu.

**Renvois :** [lecture artistique](../../litd_universe/libraries/artistic_references/ETUDE_LECTURE_CONCEPTION_ART_LITD.md), [grammaires picturales](../../litd_universe/libraries/paintings/ETUDE_GRAMMAIRES_PICTURALES.md) et [paramètres matière](../../litd_universe/libraries/materials_textures/ETUDE_PARAMETRES_PBR_CONCEPTION.md).

## JEU-07 · Budget de performance et coût réel de changement d'outil

**Utilité : pertinente avant arbitrage.** Relie le [dossier des frameworks](frameworks/README.md) et la section 8 de la bibliothèque. Le [profileur visuel Godot](https://docs.godotengine.org/en/stable/tutorials/scripting/debug/debugger_panel.html) donne des mesures distinctes du rendu ; le retour de Red Hook sur les environnements rappelle que le temps passé hors moteur compte aussi. Les mesures d'un export PC ne présument ni un résultat mobile ni une équivalence avec l'éditeur.

**Sujets et épreuve proposée :** établir un paquet-test de scène existante et une séquence identique (entrée, tour chargé, retour), avec appareil, version, export, résolution et état initial consignés. Relever temps médian et p95 par image, pic mémoire, temps de chargement à froid puis à chaud, minutes de corrections, taille du paquet. Pour un outil alternatif, ajouter coût de création, réimport, dépendances et coût de retour arrière ; contrôler la licence et les droits des médias séparément auprès de la source officielle avant tout achat ou adoption. Ne classer aucun candidat aux mesures manquantes comme gagnant. Hypothèse réfutable : l'outil alternatif réduit le temps complet de production sans régression de lecture ou de répétabilité. Pas de benchmark Hollowbrook redondant.

## JEU-08 · Verticale répétable : contrôle d'ajout de contenu

**Recette associée :** [JEU-08, production répétable sur un second témoin](LITD1_JEU08_PRODUCTION_REPETABLE.md) : cinq épreuves, non exécutées.

**Utilité : prioritaire après JEU-01.** La [porte de validation PC existante](../PC_VERTICAL_SLICE_PRODUCTION_GATE.md) donne un point de départ ; le [postmortem d'Into the Breach](https://www.gdcvault.com/play/1025772/) documente le travail entre premiers prototypes et règles finales, pas une durée à reproduire. Démontrer une séquence une fois n'établit pas qu'on peut produire la suivante à coût régulier.

**Sujets et épreuve proposée :** refaire une petite variation jouable avec les mêmes outils, sans déplacer le jalon de production : un décor de seconde zone, une rencontre, une variation de pièce d'équipement et une ligne de journal. Suivre d'abord un parcours de référence, puis substituer un seul contenu à la fois. Examiner temps de fabrication répétée, modifications nécessaires au Core (attendu pour l'essai : aucune), cohérence du retour, réutilisation des validateurs existants et contrôle après import. Séparer preuves du laboratoire, revue visuelle humaine et essais d'expérience. Si le deuxième cas oblige à recoder un contrat ou multiplie les exceptions, documenter le goulot avant de produire en masse. Pas de nouveau laboratoire ni de modification du jeu dans cette annexe.

## JEU-09 à JEU-13 · Écriture, son et mise en scène

[Scénarisation, mise en scène jouable et son](LITD1_JEU09_JEU13_NARRATION_MISE_EN_SCENE_SON.md) : cinq approfondissements, inventaire de l'existant et douze cas non exécutés. Rapproche les fonds narratifs, sonores et cinématographiques ; ne crée pas de bibliothèque, de règle ou de laboratoire.

## Traçabilité, arrêt et revalidation

- Premier ordre conseillé : JEU-01 puis JEU-08 sur le même exemplaire, JEU-02 pour la lecture de la boucle, JEU-03 et JEU-05 sur les dispositifs existants. JEU-04 peut commencer sur un écran existant sans choix de marchés. JEU-06 et JEU-07 sont des aides à l'arbitrage, pas des options décidées.
- Toute épreuve devra identifier version, scène, données, observateur, résultat et contre-exemple. Si des essais sont réalisés ultérieurement, déposer preuves et emplacements auprès du chantier correspondant et les relier au [document maître](../conception/LITD1_DOCUMENT_MAITRE.md) après réconciliation de sa version. Une recommandation expirera si les règles, les références artistiques, la plateforme, la version de moteur ou les conditions des sources changent.
- Aucun asset, adaptation, résultat mesuré, licence acquise, décision de migration ou modification du Core. Pas de modification des index gelés.

**Complément JEU-02 / JEU-05 :** [Recette HUD et carte](LITD1_JEU02_JEU05_RECETTE_HUD_CARTE.md) en dix cas, sans nouvel essai.

**Complément JEU-03 :** [Économie de l'expédition et choix de retour](LITD1_JEU03_ECONOMIE_EXPEDITION.md) : huit cas et protocole d'équilibrage, non exécutés.

## Technologies de production · deux thèmes complémentaires

- [Codage en C#](../../litd_universe/libraries/technologies/PRODUCTION_CODAGE_CSHARP.md) : structures de données, règles de combat indépendantes du moteur, tests et limites de portabilité.
- [Unity](../../litd_universe/libraries/technologies/PRODUCTION_UNITY_LITD.md) : qualification d’un moteur candidat, rendu 2,5D, intégration et coût de transfert.

Ajouts du 14 décembre 2026, hors des 83 rubriques encyclopédiques. Aucun changement de moteur ni résultat de test.


## JEU-14 à JEU-16 · Première expédition vérifiable

- [JEU-16 · Recette du parcours témoin](LITD1_JEU16_RECETTE_EXPEDITION_TEMOIN.md) : fiche principale, de la préparation au retour avec conséquence et reproduction.
- [JEU-14 · Les premières minutes sans aide](LITD1_JEU14_PREMIERES_MINUTES.md) : compréhension de l'ouverture, de la carte et du premier tour.
- [JEU-15 · Défaite, interruption et reprise](LITD1_JEU15_DEFAITE_INTERRUPTION_REPRISE.md) : perception du joueur et correspondance avec l'état réellement retrouvé.

Les trois recettes sont documentaires, non exécutées. Elles réutilisent les critères et laboratoires existants, sans élargir le périmètre de la verticale PC ni rouvrir SQLite.

Les addenda MIG-UNITY-01 des trois recettes précisent la requalification sous Unity.
