# LITD 1 · De l'écriture à la scène jouable : scénarisation, mise en scène et son

**Date :** 6 décembre 2026. **Statut :** recherche documentaire et recette proposée, non exécutée. **Révision inspectée :** `061920885f82188157a385ef0c8f10c1b1e88ad8`. **Rattachement :** [études comparatives de création](LITD1_CREATION_JEU_VIDEO_ETUDES_COMPARATIVES.md). Aucun changement des 19 bibliothèques, des 83 thèmes ou des 1 037 sous-thèmes indexés. JEU-09 à JEU-13 sont des compléments de méthode, pas les quatre thèmes historiques non identifiés. Ne change ni la campagne ni le périmètre de la verticale PC.

## Ce qui existe et ce qu'il reste à relier

| Domaine | Documents présents dans le dépôt | Lacune de conception ou de preuve |
| --- | --- | --- |
| Scénarisation | [Bibliothèque narrative transmédiatique](../design/narrative_library.md), [psychologie narrative et causalité](litd1_personnages/INDEX_BIBLIOTHEQUE_PSYCHOLOGIE_NARRATIVE.md), [scénario principal du cycle initial](../LITD1_SCRIPT_NARRATIF_PRINCIPAL.md), [standard des quêtes secondaires](../design/sidequest_narrative_standard.md). | Ces travaux couvrent déjà causalité, embranchements, révélations et conséquences. Il manque, pour le parcours témoin en cours, une fiche qui relie chaque information observée à la décision du joueur puis à l'état réellement retrouvé au retour. Ne pas réécrire les dix chapitres. |
| Effets sonores | [Sons et musiques](../../litd_universe/libraries/sound_music/ENCYCLOPEDIC_INDEX_V2.md) : Foley, monde, combat/impact, musique et droits. [Sonothèque source](../audio/SFX_SOURCE_LIBRARY.md) : provenance, recettes et lignée des sons. [AudioDirector](../design/audio_director_v1.md), [audio narratif](../design/narrative_audio_pass_21.md) et [minimum audio de la verticale](../design/visual_slice_audio_map.md) : intentions et preuves antérieures à requalifier. | Vérifier les signaux utiles au joueur quand musique, voix, bruitages et ambiance se superposent, puis sans son. La cible de la sonothèque n'est pas un inventaire de sons livrés ; ses règles ne prouvent pas la disponibilité ni les droits de chacun. |
| Mise en scène | [Direction corporelle et cinématographique](../design/physical_cinematic_direction.md), [grammaire caméra](../../data/cinematic_grammar.json), [plans de la démo](../../data/demo_cinematic_blocking.json), [effets visuels](../../litd_universe/libraries/visual_effects/ENCYCLOPEDIC_INDEX_V2.md). | La grammaire existe : intention, placement, regard, caméra, lumière, son et restitution du contrôle. Ce qui reste à prouver est la continuité dans le parcours témoin actuel. Les personnages et plans historiques des exemples ne sont pas automatiquement ceux de ce parcours. |

**Priorité :** démarrer par une seule boucle préparation → nœud → rencontre → retour avec conséquence visible, en utilisant les scènes et données disponibles. Si une étape n'est pas jouable dans le témoin, noter laquelle et pourquoi ; une capture montée ne la remplace pas. Cette épreuve réduite ne remplace ni la [porte de production PC](../PC_VERTICAL_SLICE_PRODUCTION_GATE.md) ni ses [playtests naïfs](../PLAYTEST_5_NAIVE_TESTERS_PROTOCOL.md). Pas de dialogue, asset, cinématique ou système nouveau par défaut.

## Cinq approfondissements

### JEU-09 · Scénarisation interactive : information, choix, conséquence
**Prioritaire · scénario, exploration et retour.** Pour chaque moment, relever : objectif immédiat, indice effectivement visible, choix disponible selon les règles, coût connu avant décision, action, conséquence directe et trace visible au retour. Séparer ce que sait le joueur de ce que contient le scénario. Pour une branche ou un refus déjà prévu, vérifier le contre-exemple et ne pas inventer une issue si elle manque. La causalité se juge sur l'état et ce qui est compris, pas sur la longueur du dialogue. Réutiliser la grille de [scènes causales](litd1_personnages/SCENARIOS_FICHES_SCENES_CAUSALES_003.md).

### JEU-10 · Mise en scène jouable : regard, espace et reprise
**Prioritaire · mise en scène, animation, carte et interface 2.5D.** Préparer le placement et le regard avant la caméra. Comparer à actions et dialogue constants : A, cadrage de jeu fixe ; B, un recadrage justifié par une information. Conserver A si B n'améliore pas la compréhension ou masque une cible, un chemin ou l'interface. Au retour, vérifier position, orientation utile, focus et disponibilité des commandes. Si une option de passage ou d'interruption existe déjà, comparer l'état persistant avec la lecture complète ; sinon marquer le cas non applicable. Un plan plus spectaculaire ou une coupe fluide ne prouve pas une reprise correcte.

### JEU-11 · Écriture sonore et mixage : l'indice avant l'ambiance
**Prioritaire · bruitages, combat, exploration et dialogues.** Pour chaque événement audible, relever sa fonction : information critique, confirmation d'action, ambiance ou accent dramatique. Garder les réglages constants entre passage normal, voix superposée et son coupé. Si la voix masque l'indice, comparer d'abord la priorité des couches et la restitution du mix à la fin de la réplique, plutôt que monter le volume général. Tester au moins une fois en mono à niveau comparable : un panoramique seul ne suffit pas à porter une information indispensable. Ne pas transformer une ambiance en alerte obligatoire. Les bus de Godot sont un moyen de séparer et régler les familles, pas une preuve d'intelligibilité.

### JEU-12 · Récit par l'espace et le montage audiovisuel
**Pertinent · environnements, lore, effets visuels et son.** Sur un seul lieu, distinguer trois fonctions : où aller, ce qui s'est passé, ce qui ne doit pas encore être révélé. Comparer la lecture avec cadrage, lumière et ambiance, puis sans le canal secondaire ; vérifier qu'une belle silhouette n'est pas prise pour un passage. L'inspiration sino-gothico-dark fantasy guide la composition ; aucun symbole réel ni élément d'une œuvre n'est recopié. Si l'indice doit rester ambigu, noter précisément quelle information est cachée et laquelle doit rester intelligible.

### JEU-13 · Accessibilité et continuité des scènes
**Prioritaire · HUD, dialogue, sous-titres et localisation.** Distinguer sous-titres de paroles et légendes des sons informatifs. Un équivalent visuel ne doit révéler ni une source cachée ni une direction que le joueur ne connaît pas. Réutiliser [JEU-04](LITD1_JEU04_RECETTE_LOCALISATION.md) pour les textes longs, le focus et la lisibilité ; un sous-titre lisible n'est pas une preuve si le joueur perd le signal du HUD derrière lui. Garder la même vérité de gameplay avec/sans son, sans imposer du doublage ou une langue de publication.

## Douze cas d'usage à vérifier, pas un nouveau laboratoire

| Cas | Observation attendue | Contre-épreuve |
| --- | --- | --- |
| SCN-01 · Départ | Le joueur peut dire ce qu'il cherche et nommer son premier choix sans connaître le scénario. | La consigne décorative est prise pour une obligation, ou l'objectif reste introuvable. |
| SCN-02 · Décision | Avant d'agir, le joueur distingue ce qui est certain et ce qui est incertain. S'il existe une branche de refus, elle mène à l'état prévu. | Le texte promet une issue, révèle un secret ou annonce une option indisponible. |
| SCN-03 · Conséquence | Au retour, une trace existante correspond à ce qui a été fait ; relever écran et état. | Comparer avec un parcours témoin différent quand les règles le permettent ; vérifier que la trace ne se déclenche pas dans les deux cas par erreur. |
| SCN-04 · Placement | Une vignette sans dialogue permet de repérer la personne, la sortie ou l'objet utile. | Le témoin fixe est aussi clair que le nouveau plan : ne pas ajouter de coupe sans bénéfice. |
| SCN-05 · Reprise | Après la scène, le joueur sait où il est et peut agir au clavier ou à la manette pris en charge. | Perte de focus, inversion de l'axe utile, action déclenchée par erreur. |
| SCN-06 · Passage | Si le passage est déjà possible, lecture complète et passage aboutissent aux seuls états autorisés. | Indice indispensable perdu, récompense ou conséquence doublée. |
| SCN-07 · Priorité sonore | Un signal critique fictif reste identifiable lorsque voix et musique se superposent. | Une ambiance suggère une fausse urgence ou la réplique efface le signal utile. |
| SCN-08 · Fin de réplique | La fin d'un dialogue restaure le mix adapté au contexte courant. | Un changement de contexte durant la scène laisse le mix atténué ou rétablit un ancien contexte. |
| SCN-09 · Sans son | Le joueur privé du son peut encore identifier l'action critique grâce à l'information autorisée. | Le texte ou l'icône donne trop d'informations ou arrive après la décision. |
| SCN-10 · Lieu lisible | Sur un nœud témoin, le joueur distingue décor, chemin disponible et trace du passé. | Le contre-exemple montre qu'une lueur ou un bruit décoratif attire vers une sortie inexistante. |
| SCN-11 · Sous-titre long | Sous-titre, repère de locuteur si nécessaire et texte d'action restent visibles sans recouvrir le HUD utile. | Rejouer en texte artificiellement allongé ; surveiller la perte simultanée du signal et de la consigne. |
| SCN-12 · Répétition | Rejouer à données et règles identiques avec une seule variation de mise en scène ; vérifier l'état au retour. | Différence d'état inexpliquée, multiplication des exceptions ou duplication d'un outil existant. |

**Trace à conserver :** révision, scène et état initial, objectif, variante, périphérique et réglages audio, instant où le signal devient disponible, réponse libre du joueur, capture ou court enregistrement, résultats d'état avant/après, limites et décision. Prioriser SCN-03, SCN-05 et SCN-09. Critères proposés : pas de divergence d'état imputable à la mise en scène, pas de signal nécessaire perdu sans équivalent, pas de commande de reprise inaccessible. Une gêne esthétique est à noter sans la confondre avec un blocage. Sans capture ni état comparé, statut « à vérifier ».

## Sources, confiance et limites

- [Chris Bourassa, direction créative de Darkest Dungeon](https://gdcvault.com/play/1023424/A-Torch-in-the-Dark) : la présentation relie choix artistiques et intention de jeu. Source de première main sur cette démarche, pas une comparaison mesurée ni un style à imiter.
- [Godot 4.7, bus audio](https://docs.godotengine.org/en/4.7/tutorials/audio/audio_buses.html) : séparation, acheminement et effets ; ne détermine aucun niveau de mix pour LITD.
- [Xbox Accessibility Guideline 103](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103) et [104](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/104) : canaux supplémentaires et différence entre sous-titres et légendes ; n'imposent pas de divulguer des indices cachés.
- Confiance élevée sur les références présentes et les capacités documentées, moyenne sur leur transfert, inconnue sur la scène jouable tant qu'elle n'a pas été observée. Références externes `REFERENCE_ONLY`, aucun contenu repris. Pour tout son réel réutilisé ultérieurement, vérifier la provenance et les droits dans la sonothèque source. Revalider après changement de scène, règles de révélation ou de retour, interface, mix ou moteur.
