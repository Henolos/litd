# Unity · étude du moteur pour LITD

- Date de qualification documentaire : 2026-12-14.
- Domaine : Technologies de production / moteur de jeu. Hors technologies de l’univers.
- Utilité : pertinente pour qualifier une option de réalisation de la boucle jouable et du rendu 2,5D. Statut : `experimental`. Confiance haute sur les fonctions décrites par Unity, moyenne sur leur applicabilité à LITD, non mesurée.
- Périmètre : Unity est documenté comme candidat. Cette fiche n’entérine ni migration depuis Godot, ni achat, ni dépendance envers ORK ou AnyRPG.

## Sous-thèmes

1. **Scènes, composants et prefabs.** Cartographier préparation, carte à nœuds, combat et retour au Sanctuaire ; mesurer le coût de remplacement d’un élément sans reprendre les règles.
2. **Données d’auteur et données de partie.** Les ScriptableObjects peuvent porter des définitions d’équipement ou de contenu. Ne pas les confondre avec l’état d’une expédition ni la sauvegarde persistante dans une version distribuée.
3. **Rendu 2,5D et animation.** Comparer sur une scène témoin l’éclairage, la profondeur, les silhouettes de profil et les équipements interchangeables. Le rendu 2D d’URP est une option à examiner, pas la preuve que tous les effets 2D/3D visés cohabitent ni que le budget de performance est tenu.
4. **Interface, entrées et audio.** Vérifier que le tour actif, la cible valide et les signaux prioritaires restent lisibles avec les effets, et que les actions essentielles n’exigent pas de repère exclusivement sonore.
5. **Tests, builds et coût de transfert.** Séparer tests Edit Mode, Play Mode et essai dans un build Windows. Mesurer temps d’intégration, retouches, comportement de reprise et performances sur le même matériel. Estimer séparément le coût des plugins, de formation et de maintenance.
6. **Licence et réversibilité.** Vérifier les conditions du moteur, des packages et des assets avant engagement. ORK et AnyRPG sont des pistes à qualifier indépendamment, pas des prérequis.

## Sources et limites

- Unity : [ScriptableObject](https://docs.unity3d.com/6000.1/Documentation/Manual/class-ScriptableObject.html), [Renderer 2D d’URP](https://docs.unity3d.com/6000.0/Documentation/Manual/urp/2DRendererData-overview.html), [Unity Test Framework](https://docs.unity3d.com/kr/current/Manual/com.unity.test-framework.html), [conditions de l’éditeur](https://unity.com/legal/editor-terms-of-service).
- [Thème Codage en C#](PRODUCTION_CODAGE_CSHARP.md) et [JEU-07 / JEU-08](../../../docs/research/LITD1_CREATION_JEU_VIDEO_ETUDES_COMPARATIVES.md) : distinguer compatibilité des règles, qualité perceptible et coût de production.
- Sources de référence seulement ; aucun asset, plugin ni extrait importé. Une démonstration Unity ou une documentation éditeur ne prouve ni la parité avec LITD ni une économie de temps.

## Qualification proposée

Rejouer sur une version figée le parcours préparation → nœud → combat → retour, avec mêmes données, critères et machine que le témoin Godot. Relever écarts de règles, lisibilité du HUD, conséquence persistante après relance et effort réel de modification d’un contenu. Si le témoin de référence ne prouve pas une étape, noter l’étape bloquée plutôt que conclure à une parité. Aucun prototype ni test exécuté. Revalider si l’éditeur, le pipeline de rendu, les dépendances, les conditions commerciales ou les cibles LITD changent.

## Manuel de prise en main d'Unity · de l'éditeur au build

Les repères ci-dessous s'appuient sur [Unity Learn Essentials](https://learn.unity.com/pathway/unity-essentials) et le [manuel Unity 6.0](https://docs.unity3d.com/6000.0/Documentation/Manual/UnityManual.html). Les chemins de menus et versions de packages sont à revérifier dans l'éditeur choisi. L'exercice est un bac à sable, pas un remplacement de LITD.

| Étape | Ce qu'on fait | Preuve à garder |
|---|---|---|
| Environnement | Installer via Unity Hub un éditeur identifié et seulement les modules cibles nécessaires. Créer un projet d'essai 2D et vérifier le pipeline de rendu sélectionné. Décider du choix final du pipeline seulement après comparaison d'une scène réelle. | Version exacte de l'éditeur, pipeline, plateforme, commit, dépendances. |
| Prise en main | Naviguer entre Hierarchy (objets de la scène), Scene (édition), Game (vue du joueur), Inspector (réglages), Project (ressources) et Console. Créer une scène, ajouter un sprite puis caméra et composant. | Scène sauvegardée ; vérifier ce qui persiste après sortie du mode Play plutôt que supposer que les changements de jeu sont conservés. |
| Scènes et ressources | Faire des scènes de test Préparation, Carte, Combat et Retour. Utiliser un prefab pour répéter un combattant ; variantes seulement si elles réduisent les retouches. Garder les références d'assets et leurs fichiers `.meta` dans Git, les caches régénérables hors version. | Le prefab se décline sans modifier l'original ni perdre les liaisons après un nouveau checkout. |
| Package Manager et projet | Séparer packages Unity officiels, tiers et outils de test. Versionner `ProjectSettings`, le manifeste et le verrou de packages ; noter licence et version des dépendances. Ne pas importer un framework RPG avant de prouver un besoin précis. | Ouverture sur une installation propre avec les mêmes versions ; inventaire des licences. |
| Écriture de scripts | Créer un script attachable à un GameObject ; exposer des références privées avec `[SerializeField]`. Préférer l'injection/configuration explicite à des recherches globales répétées. Examiner les références manquantes dans l'Inspector. | Un composant reçoit une commande, valide son entrée et affiche un résultat lisible. |
| Entrées et HUD | Avec Input System si retenu, regrouper navigation, confirmation, annulation et inspection en actions. Relier l'entrée au contrôleur plutôt qu'aux dégâts. Évaluer uGUI ou UI Toolkit sur focus clavier/manette, lisibilité, texte long et comportement pendant le chargement. | Joueur actif, actions et cibles reconnaissables sans dépendre uniquement de la couleur. |
| 2,5D, animation et effets | Tester tri des sprites, couches, occlusion, éclairage, ancrages d'équipement, profils gauche/droit, particules, polices et contraste. Dans le prototype, une timeline d'animation ou un effet illustre le résultat ; il ne modifie pas les règles. | Captures avant/après sur plusieurs états ; mesurer ce qui devient illisible quand lumière et effets s'accumulent. |
| Son et mise en scène | Séparer musique, ambiance, voix et effets dans le mixage. Marquer l'événement de jeu d'un signal audio et, s'il est essentiel, d'un repère visuel ou textuel. Éviter qu'un changement de scène rejoue un signal déjà consommé. | Test avec son coupé, puis volume normal ; distinguer signaux prioritaires et décoration. |
| Construction et livraison | Créer un profil de build, lister les scènes, compiler la cible, lancer hors éditeur puis vérifier les logs et les états de retour. Examiner Mono/IL2CPP et la suppression de code uniquement pour la cible qui sera testée. | Numéro de build, commit, cible, saisie clavier/manette, erreurs rencontrées et preuves de retour/redémarrage. |

### Programmer correctement dans le moteur

- **Cycle de vie.** `Awake` initialise les dépendances propres au composant ; `OnEnable`/`OnDisable` encadrent les abonnements ; `Start` prépare ce qui doit attendre le premier démarrage. Ne pas supposer l'ordre entre deux objets différents ; orchestrer explicitement l'initialisation. `Update` suit les images, `FixedUpdate` le pas de physique ; aucun des deux n'est une horloge métier de combat au tour par tour. [Ordre des événements](https://docs.unity3d.com/6000.0/Documentation/Manual/execution-order.html).
- **Trois responsabilités.** Domaine C# pur (règles), adaptateurs Unity (entrées, scène, stockage) et présentation (HUD, animation, audio). Une assembly definition permet de rendre ces dépendances visibles ; le domaine ne doit pas référencer la présentation. Émettre un résultat de combat une fois ; le HUD et les effets le consomment sans réappliquer les dégâts.
- **Sérialisation.** Distinguer champs sérialisables par Unity, définitions partagées (ScriptableObjects) et état propre à une partie. Les propriétés ordinaires, certains conteneurs et types ne suivent pas les règles du .NET général. Éviter de muter une définition partagée pour stocker le résultat d'une expédition. Employer une sauvegarde versionnée séparée. [Règles de sérialisation](https://docs.unity3d.com/6000.0/Documentation/Manual/script-serialization-rules.html).
- **Asynchrone et scènes.** Un chargement peut survivre à la vue qui l'a lancé. Prévoir annulation et traitement des erreurs ; ne toucher aux objets Unity que selon les contraintes du thread principal. Une coroutine n'est pas un thread. Tester aussi le mode Play avec/sans rechargement du domaine si cette option est utilisée : observations et abonnements statiques ne doivent pas se multiplier.
- **Débogage et coûts.** Utiliser Console et points d'arrêt pour un premier défaut ; profiler ensuite CPU, GPU, mémoire et allocations dans un build sur la cible, pas seulement dans l'éditeur. Ne pas multiplier `Update`, instanciations et chargements sans mesurer. Si Addressables, Jobs/Burst ou ECS sont envisagés, isoler d'abord un problème mesuré et documenter le coût de la solution. [Unity Profiler](https://docs.unity3d.com/6000.0/Documentation/Manual/Profiler.html).
- **Tests.** Edit Mode pour règles et validation des données, Play Mode pour scènes, événements et liaisons, build exporté pour la plate-forme. Le cadre de test est fourni par [Unity Test Framework](https://docs.unity3d.com/6000.0/Documentation/Manual/com.unity.test-framework.html) ; il ne décide ni de la lisibilité ni du plaisir de jeu.

### Atelier témoin LITD : une expédition sans dépendance RPG

1. **Préparation.** Charger deux définitions d'équipement fictives ; donner au joueur un choix qui change une donnée explicitement observable.
2. **Carte.** Ouvrir un graphe minimal à nœuds. Vérifier que consulter la carte n'exécute pas de déplacement et qu'un nœud inaccessible ne déclenche pas la transition.
3. **Combat.** Rejouer un cas de référence avec les mêmes commandes et la même graine dans le domaine. Refaire la scène à deux cadences d'affichage : la même trace de tours et d'impacts doit ressortir, même si les animations diffèrent.
4. **Retour et relance.** Faire constater ce qui est réellement conservé, quitter puis relancer le build. Une navigation qui revient au Sanctuaire sans conséquence sauvegardée ne compte pas comme succès.
5. **Réemploi.** Changer un équipement ou un décor sans retoucher les règles, rejouer la boucle et noter temps de retouche, erreurs d'assets et lisibilité. Comparer avec le témoin Godot sur un même périmètre, pas avec un exemple éditeur préfabriqué.

**Parcours avancés à ouvrir sur besoin démontré :** import et variante d'assets ; rig 2D et Animator ; shaders et éclairage URP ; scènes additives et adressage des ressources ; réaffectation des contrôles ; localisation et accessibilité ; audio dynamique ; erreurs et reprise ; intégration continue et publication ; profiling et optimisation ; outillage d'éditeur, jobs et données massives. Ce sont des pistes documentaires, pas des dépendances. L'atelier et les tests n'ont pas été exécutés. Revalider les liens, l'éditeur, les packages et les cibles au début de toute qualification.

## Faire un jeu dans Unity, du concept au dernier correctif

Ce parcours couvre les étapes de fabrication d'un jeu, pas seulement les fonctions de l'éditeur. Le [guide de création LITD](../../../docs/research/BIBLIOTHEQUE_CREATION_JEU_VIDEO.md) contient les principes transversaux ; les étapes ci-dessous précisent leur mise en pratique dans Unity. Les livrables et critères sont proposés : aucun ne constitue une validation de LITD.

### 1. Concept, public et périmètre

Décrire en une phrase l'expérience joueur, trois piliers et ce qui n'entre pas dans la première version. Documenter plateformes, contrôles, contraintes de matériel, accessibilité et objectifs de distribution. Dessiner la boucle principale, puis le passage entre une partie et la suivante. Pour LITD : distinguer préparation, choix d'itinéraire, tactique du combat et conséquences du retour. Chiffrer le coût d'un niveau, d'une rencontre et d'un personnage avant de promettre une quantité de contenu. **Livrable :** page de vision, liste de risques, petite liste de contenus indispensables et critères d'arrêt.

### 2. Préproduction : prototypes isolés et choix techniques

Installer une version d'éditeur identifiée ; créer des scènes temporaires avec formes simples et sons provisoires. Éprouver séparément le risque gameplay, le risque de rendu et le coût de fabrication. Choisir les options à comparer avant de mesurer : même contenu, mêmes cibles, même parcours, mêmes critères. Examiner contrôles, taille des builds, licences, outils d'équipe et portabilité. Aucun achat ou changement de moteur n'est requis pour consigner des hypothèses. **Livrable :** prototypes jetables, traces des essais et journal des choix reportés. Voir [Creative Core: Prototyping](https://learn.unity.com/project/creative-core-prototyping).

### 3. Verticale jouable : relier design, code et expérience

Construire un court trajet de qualité représentative, de la première décision au retour, plutôt que multiplier les scènes indépendantes. Rendre visibles la résolution des commandes, les conséquences d'un échec et ce que la sauvegarde préserve. Tester un second contenu créé avec le même procédé pour estimer le coût réel de production. **Livrable :** build identifiable, recette manuelle et automatique, liste des écarts. Voir [JEU-08](../../../docs/research/LITD1_JEU08_PRODUCTION_REPETABLE.md).

### 4. Production : gameplay et game design

| Discipline | Fabrication et mise à l'épreuve sous Unity |
|---|---|
| Boucles et verbes | Cartographier action → information → conséquence → nouveau choix. Distinguer action du joueur, décision métier et feedback visuel. Mesurer où les joueurs bloquent ou se trompent plutôt que corriger uniquement d'après une impression. |
| Combat, commandes, IA | Réunir règles dans un domaine C# testable, commandes de l'interface et événements de présentation séparés. Pour un combat à tours, observer ordre, cibles et conséquences ; ne pas utiliser l'animation comme chrono métier. Commencer par une IA lisible et quelques comportements observables ; navigation, perception et décision sont des couches différentes. |
| Exploration et niveaux | Passer du graphe/plan au blockout, puis tester embranchements, lignes de vue, repères, rythme et retours avant la décoration. En génération procédurale, garder graines, cas irréalisables et chemins de secours. Une NavMesh 3D ne remplace pas le graphe d'expédition. |
| Progression et économie | Suivre récompenses, dépenses, puissance et décisions sur plusieurs sessions. Tester les états pauvres en ressources aussi bien que les cas idéaux ; distinguer option indisponible, option non repérée et option repérée mais rejetée. Voir [JEU-03](../../../docs/research/LITD1_JEU03_ECONOMIE_EXPEDITION.md). |
| Narration et mise en scène | Écrire intention et information indispensable avant caméra, dialogues, ambiance, lumière et montage. Vérifier la priorité des signaux, les interruptions, la reprise et la lisibilité sans son. Dans les séquences jouables, décider ce que le joueur peut encore faire ; ne pas bloquer ses entrées par inadvertance. Voir [JEU-09 à 13](../../../docs/research/LITD1_JEU09_JEU13_NARRATION_MISE_EN_SCENE_SON.md). |
| UX et accessibilité | Tester menu, HUD, focus clavier/manette, actions remappables, options sonores et visuelles, sous-titres, taille de texte, contraste et modes d'affichage. Faire jouer sans aide, avec tâches observables. Voir [recette HUD et carte](../../../docs/research/LITD1_JEU02_JEU05_RECETTE_HUD_CARTE.md) et [localisation](../../../docs/research/LITD1_JEU04_RECETTE_LOCALISATION.md). |
| Données et contenu | Donner des identifiants stables aux rencontres, objets et textes ; distinguer définition d'auteur, état de partie et version de sauvegarde. Outiller la création d'une rencontre et le contrôle de références plutôt que copier une scène complète. Tracer origine, droits et réutilisation de chaque asset. |
| Systèmes conditionnels | Multijoueur, services en ligne, achats intégrés, mods, télémétrie, AR/VR : sujets à considérer uniquement si le jeu les exige. Chaque ajout demande un prototype, des coûts d'exploitation, un mode de panne et une vérification des données et permissions. Ils ne sont pas proposés comme fonctionnalités LITD. |

### 5. Production visuelle : parcours 2D, 3D et 2,5D

Deux axes indépendants : **comment la scène est rendue** et **comment ses règles/sa physique sont calculées**. Le [réglage 2D/3D de l'éditeur](https://docs.unity3d.com/6000.0/Documentation/Manual/2DAnd3DModeSettings.html) règle des défauts ; il ne transforme pas les composants ni ne décide du gameplay.

| Chantier | Jeu 2D | Jeu 3D | Contrôle hybride / LITD |
|---|---|---|---|
| Monde et caméra | Sprites, pixels par unité, caméra orthographique, grilles et Tilemaps si utiles ; repères de caméra et tri par couches. | Meshes, échelle/unité, caméra perspective ou orthographique, volumes, culling et parcours en profondeur. | Comparer un décor 2D éclairé, des plans 2D au sein d'un décor 3D et un témoin 3D avec acteurs 2D. Même cadrage et mêmes lectures joueur ; aucune option retenue par cette fiche. |
| Ressources et animation | Import et découpe, atlas, pivots, poses, rig 2D et déformations ; ancrages d'équipements, profils distincts si nécessaire. | Import de maillages, UV, matériaux, rig, animation, retargeting compatible, LOD et collision simplifiée. | Mesurer temps de retouche quand l'équipement change. Vérifier que les mains, silhouettes et points de contact restent lisibles de chaque côté ; pas de miroir automatique sans revue. |
| Interaction et physique | `Collider2D`, `Rigidbody2D`, matrice de couches et requêtes `Physics2D` si l'interaction est physique. | `Collider`, `Rigidbody`, requêtes `Physics`, navigation 3D si nécessaire. | Les simulations 2D et 3D ne se détectent pas mutuellement. Pour un choix tactique, préférer une commande fondée sur un identifiant/rang et non sur une collision visuelle. |
| Éclairage et matière | Renderer 2D URP, lumières 2D, normal maps de sprites selon besoin, ombres de lecture. | Lumières 3D, ombres, probes/baking selon scène, shaders et matériaux du pipeline choisi. | Un effet correct dans un renderer n'est pas garanti dans l'autre. Tester occlusion de sprites, ombres, transparence, post-traitement et HUD dans le même build. |
| Performance | Surveiller transparences superposées, taille d'atlas et remplissage écran. | Surveiller ombres, géométrie, matériaux, lumières, LOD et mémoire. | Mesurer CPU/GPU, temps de frame, mémoire et chargement sur la même machine ; conserver captures et réglages. La moyenne seule peut cacher les saccades. |
| Niveau et feedback | Favoriser silhouettes et repères nets, contrôle en plan et zones lisibles. | Favoriser repères spatiaux, collisions, caméra confortable et occlusion maîtrisée. | Dans un combat de profil, distinguer avant-plan, acteurs et HUD : une brume ou lumière spectaculaire n'est valable que si la cible et l'action restent identifiables. |

Sources : [développement 2D](https://docs.unity3d.com/6000.0/Documentation/Manual/Unity2D.html), [physiques 2D et 3D](https://docs.unity3d.com/6000.0/Documentation/Manual/PhysicsSection.html), [Renderer 2D URP](https://docs.unity3d.com/6000.0/Documentation/Manual/urp/2DRendererData-overview.html), [Unity Learn](https://learn.unity.com/pathways). Les outils de caméra, shaders, physique et import restent à vérifier à la version retenue.

### 6. Alpha et bêta : produire puis stabiliser

À l'alpha, viser une boucle complète avec données de test : commencer, jouer, perdre ou revenir, sauvegarder, relancer et terminer. Séparer défauts bloquants, règles inexactes, ergonomie et qualité de présentation. À la bêta, geler les nouveaux systèmes ; couvrir les régressions, cartes et cas limites, appareils et configurations cibles, contrôleurs, langues, accessibilité, sauvegardes anciennes, stockage indisponible et installation propre. Mettre les présélections graphiques, audio et contrôles à l'épreuve dans un build exporté. Mesurer temps de chargement, fluidité et mémoire ; conserver la révision, le matériel et les traces. **Livrable :** matrice de qualité, problèmes connus, preuve de reprise et décision explicite de sortie.

### 7. Sortie : préparer le produit autant que le build

Produire un candidat identifié, archiver le build, ses symboles et sa configuration ; tester installation, mise à niveau, désinstallation et restauration. Préparer textes en boutique, captures représentatives, bande-annonce, crédits, langues, assistance et informations nécessaires à la distribution. Vérifier séparément droits des assets, conditions du moteur, exigences de la boutique et données personnelles si le produit en traite. Ne pas présumer que publier sur une plate-forme valide les autres. Prévoir un retour à une version stable en cas d'incident et tester qu'il ne casse pas les sauvegardes plus récentes. **Livrable :** checklist de lancement, build approuvé et responsable de suivi ; aucune publication effectuée par cette étude.

### 8. Après la sortie : maintenance et fin de vie

Organiser remontées de bogues, reproduction, gravité et patchs. Garder une branche stable, tester chaque migration de données et maintenir une liste de changements compréhensible. N'ajouter de télémétrie que si elle répond à une question définie et que ses données sont encadrées. Avant toute mise à niveau Unity/package, mesurer différence de rendu, performances et sauvegardes sur une copie. En fin de support, archiver code, dépendances, licences, preuves, builds et procédures de reprise ; prévenir les joueurs si des fonctions dépendent d'un service arrêté. **Livrable :** procédure de patch, de retour arrière et d'archivage.

**Lecture LITD.** Priorité éventuelle : une petite verticale de comparaison qui réunit la boucle jouable, le HUD, le rendu 2,5D et une conséquence sauvegardée. Pas de migration, de modèle économique ou d'architecture imposés. Les sources sont documentaires et aucun asset n'a été importé. Revalider selon version de l'éditeur, pipeline, cibles, données et conditions de distribution.
