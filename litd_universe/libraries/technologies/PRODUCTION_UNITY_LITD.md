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
