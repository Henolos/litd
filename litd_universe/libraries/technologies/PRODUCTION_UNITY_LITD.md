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
