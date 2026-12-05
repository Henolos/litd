# Bibliothèque LITD — création de jeu vidéo

Date de veille : 2026-09-08

## But

Cette bibliothèque sert de référence de production pour LITD Universe et, en priorité, **LITD : Les Veilleurs**. Elle ne remplace pas les bibles de gameplay, de lore ou d'art existantes : elle rassemble les méthodes de conception et de réalisation qui permettent de transformer ces intentions en un jeu testable, cohérent, performant et livrable.

Principe directeur : **concevoir l'expérience recherchée, tester les hypothèses tôt, produire seulement ce qui a été validé, mesurer ce qui peut l'être, puis itérer**.

---

## 1. Cycle de création recommandé

### 1. Vision / concept

Livrables minimaux :

- promesse joueur en une phrase ;
- public et plateformes cibles ;
- piliers de design ;
- boucle de jeu principale ;
- différenciation ;
- contraintes techniques et commerciales ;
- risques principaux ;
- critères permettant d'abandonner ou de modifier une idée.

Une fonctionnalité n'entre pas en production parce qu'elle est intéressante. Elle entre en production parce qu'elle sert un pilier, résout un problème joueur ou prouve une hypothèse.

### 2. Préproduction

Objectif : réduire les inconnues avant d'augmenter le coût de production.

À valider :

- plaisir et lisibilité de la boucle principale ;
- architecture technique ;
- direction artistique ;
- pipeline d'assets ;
- UX et contrôles ;
- budgets de performance ;
- méthode de sauvegarde ;
- localisation ;
- accessibilité ;
- capacité réelle à produire le volume de contenu prévu.

La préproduction doit livrer des **preuves**, pas seulement des documents : prototypes, tests, benchmarks et une verticale jouable.

### 3. Prototypes

Un prototype doit répondre à une question précise :

- le ciblage anatomique est-il compréhensible ?
- la Peur crée-t-elle des décisions intéressantes ?
- le combat reste-t-il lisible sur téléphone ?
- la capture d'une créature ajoute-t-elle un choix tactique ou seulement une couche de gestion ?

Le prototype peut être laid, incomplet et jetable. Son succès se mesure à la qualité de la réponse obtenue.

### 4. Vertical slice

Une verticale n'est pas un mini-jeu séparé. Elle doit prouver que les systèmes, le contenu et le pipeline fonctionnent ensemble à une qualité proche de la cible.

Elle valide notamment :

- boucle complète ;
- rendu représentatif ;
- UI/UX ;
- son ;
- sauvegarde ;
- performance ;
- production d'assets ;
- QA ;
- durée et charge de production ;
- capacité à répéter le procédé pour les chapitres suivants.

Pour les jeux systémiques, la verticale doit aussi prouver les **interactions entre systèmes**, pas seulement une courte séquence très polie.

### 5. Production

La production est une phase de répétition maîtrisée : construire du contenu avec des outils, contrats et standards déjà validés.

Règle : toute nouveauté qui modifie fortement le risque repasse temporairement en mode prototype.

### 6. Alpha

Le jeu est jouable de bout en bout avec les systèmes majeurs présents. Le contenu peut encore manquer de finition.

Priorité : intégration, bugs bloquants, rythme, économie, sauvegarde, cohérence globale.

### 7. Beta

Le périmètre est presque gelé. Les changements de fond deviennent exceptionnels.

Priorité : stabilité, performance, UX, accessibilité, compatibilité appareils, équilibrage, localisation, polish.

### 8. Release / post-release

Préparer :

- builds reproductibles ;
- conformité stores ;
- crash/ANR monitoring ;
- versioning ;
- notes de version ;
- sauvegardes compatibles ;
- plan de correctifs ;
- postmortem.

---

## 2. Game design : concevoir depuis l'expérience joueur

Le cadre MDA distingue :

- **Mechanics** : règles, données, algorithmes ;
- **Dynamics** : comportements qui émergent en jeu ;
- **Aesthetics** : expérience et émotions recherchées.

Pour LITD, une mécanique doit toujours être reliée à une dynamique observable et à un effet joueur attendu.

Exemple :

`blessure anatomique -> perte fonctionnelle et adaptation tactique -> vulnérabilité, tension, conséquence corporelle lisible`.

### Fiche obligatoire pour une nouvelle mécanique

- problème ou intention joueur ;
- pilier servi ;
- hypothèse ;
- mécanique ;
- dynamique attendue ;
- feedback visuel/sonore/haptique ;
- risques d'exploitation ou de frustration ;
- interactions avec les autres systèmes ;
- métrique ou observation de playtest ;
- critère d'acceptation ;
- critère de suppression.

---

## 3. Documentation : une source canonique, des contrats exécutables

Les documents doivent rester courts, vivants et reliés au jeu.

Hiérarchie recommandée :

1. vision et piliers ;
2. bibles spécialisées ;
3. fiches de systèmes ;
4. données structurées ;
5. contrats/audits ;
6. implémentation ;
7. tests ;
8. rapports.

Éviter les documents qui décrivent un état que le dépôt ne peut pas vérifier. Dès qu'une règle devient objectivable, la transformer en donnée ou en audit automatique.

---

## 4. Architecture Godot

Références officielles Godot : organisation de projet, scènes, scripts, autoloads, données, profilage, résolution multiple, internationalisation et audio.

Règles LITD :

- scènes réutilisables et autonomes ;
- dépendances explicites ;
- signaux/interfaces plutôt que chemins fragiles ;
- données séparées de la présentation ;
- autoloads limités aux services réellement globaux ;
- assets proches de leur domaine d'usage quand cela améliore la maintenance ;
- contenu tiers clairement isolé ;
- style GDScript uniforme ;
- aucune optimisation sans mesure ;
- profilage par scène et cas d'usage.

### Data-driven

Les héros, ennemis, compétences, blessures, loot, quêtes et paramètres d'équilibrage doivent être décrits par des données canoniques lorsque cela permet :

- validation automatique ;
- tests ;
- comparaison ;
- équilibrage ;
- localisation ;
- migration de sauvegarde ;
- génération d'outils.

---

## 5. Direction artistique

Une DA exploitable n'est pas seulement une collection d'images de référence. Elle définit un **langage visuel reproductible**.

La bible doit préciser :

- 3 à 5 piliers visuels ;
- formes dominantes ;
- silhouettes ;
- proportions ;
- valeurs clair/foncé ;
- palettes ;
- matériaux ;
- lumière ;
- niveau de détail ;
- règles de composition ;
- architecture ;
- costumes ;
- créatures ;
- UI ;
- VFX ;
- animation ;
- exemples « oui » / « non » ;
- budgets techniques par catégorie d'asset.

### Revue d'asset

Chaque asset final doit passer :

`référence -> intention -> silhouette -> valeur -> couleur -> matière -> intégration -> lecture mobile -> budget technique -> validation en jeu`.

L'asset n'est pas validé sur une planche seule. Il est validé dans la scène, à la distance et à la taille où le joueur le voit réellement.

---

## 6. UI/UX mobile

Principes :

- le toucher est l'entrée principale sur iPhone ;
- réduire les contrôles virtuels quand l'interaction directe est plus claire ;
- grandes zones tactiles et espacées ;
- état pressé visible même sous le doigt ;
- feedback multimodal : visuel + son + haptique lorsque pertinent ;
- ne jamais transmettre une information essentielle par la couleur seule ;
- tester les safe areas, découpes d'écran et ratios extrêmes ;
- utiliser anchors/containers pour la mise en page adaptative ;
- valider sur appareil réel, pas uniquement dans l'éditeur.

---

## 7. Accessibilité

Les Game Accessibility Guidelines et les Xbox Accessibility Guidelines sont utilisées comme grille de conception, même pour une sortie mobile.

Base à viser dès la préproduction :

- taille de texte lisible et réglable lorsque nécessaire ;
- contraste ;
- information non dépendante de la couleur seule ;
- sous-titres ;
- volumes séparés ;
- haptique désactivable ;
- contrôles simples, larges et reconfigurables quand applicable ;
- rythme de lecture contrôlé par le joueur ;
- sauvegarde des réglages ;
- rappel des objectifs et contrôles ;
- absence de clignotements dangereux ;
- playtests incluant des besoins d'accessibilité.

Le gore systémique doit rester mécaniquement lisible même si une option visuelle réduit son intensité.

---

## 8. Performance mobile

La performance est un budget de design.

Mesures minimales :

- FPS et frame time ;
- CPU ;
- GPU ;
- mémoire ;
- draw calls ;
- temps de chargement ;
- chauffe / throttling ;
- taille d'installation ;
- stabilité/crash/ANR.

Méthode :

`mesurer -> identifier CPU/GPU/mémoire -> corriger -> mesurer à nouveau -> tester sur appareils cibles`.

Godot rappelle que les GPU mobiles sont sensibles à l'overdraw et aux transparences superposées. Les effets plein écran, Viewports, shaders et post-traitements doivent donc être budgétés et testés tôt.

Pour LITD, conserver au minimum :

- un profil d'appareil faible/médian/cible ;
- un budget par scène ;
- un mode performance et un mode qualité seulement si les mesures montrent qu'ils sont utiles ;
- une scène de stress reproductible.

---

## 9. Audio

Pipeline :

`intention -> source -> édition -> normalisation/mix -> intégration bus -> ducking/effets -> test haut-parleur -> test casque -> budget CPU/mémoire`.

Buses recommandés :

- Master ;
- Musique ;
- Ambiance ;
- SFX ;
- UI ;
- Voix ;
- éventuellement Gore/Impact si le mix systémique le justifie.

Éviter le clipping et tester le mix sur les petits haut-parleurs de téléphone.

---

## 10. Narration et contenu

Pour un jeu systémique comme LITD, le récit doit être porté par plusieurs couches :

- action ;
- conséquence ;
- environnement ;
- texte ;
- animation ;
- audio ;
- réactions du Sanctuaire ;
- systèmes persistants.

Les révélations majeures ne doivent pas dépendre d'un seul texte ou d'une seule cinématique. La compréhension doit pouvoir émerger par recoupement.

---

## 11. Playtests

Trois familles :

### Test fonctionnel
Le système fait-il ce qui est prévu ?

### Test d'utilisabilité
Le joueur comprend-il quoi faire sans explication externe ?

### Test d'expérience
Le joueur ressent-il ce que le design cherche à produire ?

Le développeur ne doit pas expliquer pendant un test d'utilisabilité. Observer d'abord, interroger après.

Capturer :

- objectif du test ;
- profil du testeur ;
- première incompréhension ;
- hésitations ;
- erreurs ;
- temps par étape ;
- abandon ;
- commentaires spontanés ;
- ressenti après la session.

Corriger les problèmes récurrents, pas chaque préférence individuelle.

---

## 12. QA et intégration continue

Chaque changement doit être classé par risque :

- données ;
- gameplay ;
- UI ;
- sauvegarde ;
- performance ;
- rendu ;
- audio ;
- plateforme ;
- contenu narratif.

Chaque risque doit avoir un contrôle adapté : validation statique, test automatisé, smoke, test visuel ou test matériel.

Une CI verte ne signifie pas que le jeu est bon. Elle signifie que les régressions objectivables couvertes par la CI n'ont pas été détectées.

---

## 13. Localisation

Préparer la localisation avant la fin de production :

- IDs de chaînes stables ;
- aucun texte de gameplay durci dans les scènes quand il doit être traduit ;
- pseudolocalisation ;
- espaces réservés aux textes plus longs ;
- pluriels et variables contrôlés ;
- polices couvrant les langues cibles ;
- captures d'écran contextuelles pour les traducteurs.

Godot recommande l'approche par identifiants uniques pour les projets multilingues importants.

---

## 14. Production et gestion du périmètre

Toute tâche doit avoir :

- résultat attendu ;
- propriétaire ;
- dépendances ;
- risques ;
- critères d'acceptation ;
- test ;
- statut.

### Definition of Ready

Une tâche est prête si :

- elle sert un objectif clair ;
- les dépendances sont connues ;
- les assets/données nécessaires sont identifiés ;
- les critères d'acceptation existent ;
- le test est défini.

### Definition of Done

Une tâche est terminée si :

- intégrée en jeu ;
- testée ;
- documentation canonique mise à jour ;
- pas de régression connue critique ;
- performance vérifiée si concernée ;
- accessibilité/UX vérifiée si concernée ;
- sauvegarde/migration vérifiée si concernée ;
- rapport ou preuve disponible.

---

## 15. Sources de référence

### Design / production

- Hunicke, LeBlanc, Zubek — **MDA: A Formal Approach to Game Design and Game Research** : https://users.cs.northwestern.edu/~hunicke/MDA.pdf
- Game Developer — **What you should take out of Pre-Production** : https://www.gamedeveloper.com/game-platforms/what-you-should-take-out-of-pre-production
- Game Developer — **Building Simulations, Part 4 — The Connected Systems Playable** : https://www.gamedeveloper.com/production/building-simulations-part-4-the-connected-systems-playable
- Game Developer — postmortems et retours de production : https://www.gamedeveloper.com/

### Godot

- Best practices : https://docs.godotengine.org/en/stable/tutorials/best_practices/index.html
- Project organization : https://docs.godotengine.org/en/stable/tutorials/best_practices/project_organization.html
- Profiler / performance : https://docs.godotengine.org/en/stable/tutorials/scripting/debug/the_profiler.html
- Performance : https://docs.godotengine.org/en/stable/tutorials/performance/index.html
- Multiple resolutions : https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html
- Internationalization : https://docs.godotengine.org/en/stable/tutorials/i18n/index.html
- Audio : https://docs.godotengine.org/en/stable/tutorials/audio/index.html

### Mobile

- Apple Human Interface Guidelines — Games : https://developer.apple.com/design/human-interface-guidelines/designing-for-games
- Apple — Game controls : https://developer.apple.com/design/human-interface-guidelines/game-controls
- Apple — graphics performance : https://developer.apple.com/documentation/metal/improving-your-games-graphics-performance-and-settings
- Android — game performance : https://developer.android.com/games/optimize/gameperformance
- Android — game optimization : https://developer.android.com/games/optimize/overview
- Android — game quality guidelines : https://developer.android.com/games/guidelines

### Accessibilité

- Game Accessibility Guidelines : https://gameaccessibilityguidelines.com/
- Xbox Accessibility Guidelines : https://learn.microsoft.com/en-us/xbox/accessibility/guidelines

### Direction artistique

- Game Developer — **Who Needs An Art Bible? Game Art Direction From Indie To AAA** : https://www.gamedeveloper.com/design/who-needs-an-art-bible-game-art-direction-from-indie-to-aaa

---

## 16. Règle de veille

Cette bibliothèque est vivante. Toute nouvelle pratique adoptée doit répondre à trois questions :

1. Quel problème réel de LITD résout-elle ?
2. Comment la vérifier ?
3. Quel document, contrat, test ou outil devient la source canonique ?

Aucune « bonne pratique » n'est appliquée mécaniquement si elle n'améliore pas le jeu, le risque, la vitesse ou la qualité de production.

## Inventaire des études comparatives

L’inventaire vérifié des analyses de jeux et de mods est conservé dans [`GAME_STUDIES_INVENTORY_2026-10-03.md`](GAME_STUDIES_INVENTORY_2026-10-03.md), avec son snapshot structuré [`GAME_STUDIES_INVENTORY_2026-10-03.json`](GAME_STUDIES_INVENTORY_2026-10-03.json). Il distingue les preuves de code, la documentation technique, les observations historiques et les lacunes restantes ; il ne constitue pas à lui seul une promotion dans le canon LITD.


---

## Session normale et prototype temporaire inventaire/équipement — 2026-12-05

### Session scriptée, sauvegarde puis fermeture normale

- **Révision testée :** archive Hollowbrook 1.9.0 originale, SHA-256 `dce5216d1103c014e2f8f15aa3610bc7091ff6df33903016077fe92823fe2bd8`, dans la copie Linux déjà modifiée uniquement par les deux corrections diagnostiques décrites plus haut. Godot `4.7.2.stable.official.ed1daf0bf`, mode `--headless --verbose`.
- **Parcours :** le runner démarre par le bouton New game de l’écran titre, place le joueur dans la forêt, provoque la rencontre par contact, gagne le combat par les boutons d’attaque/cible du jeu, vérifie les 16 XP, revient sur la carte, ouvre le menu Pause, sauvegarde le slot 1, revient au titre par « Quit to title », reprend la partie avec « Continue », puis ferme via le bouton « Quit » du titre.
- **Résultats :** 12 assertions PASS ; victoire après deux ou trois rounds selon exécution ; XP 16 ; or 48 ; carte `forest` ; équipement restauré `cloth_chest, dagger` ; état d’inventaire et XP conservés après chargement ; bouton de fermeture normale appelé ; processus terminé avec code 0. Aucun message ObjectDB/RID/leak WARNING ou ERROR dans le journal verbeux de fermeture normale.
- **Limite :** c’est une exécution fonctionnelle pilotée par code qui émet les signaux des boutons de l’interface et marche le personnage vers l’ennemi. Elle exerce les transitions de l’application et sa fermeture normale, mais ce n’est ni un test d’utilisabilité par une personne, ni une validation visuelle, ni un benchmark GPU. Les assets et le code du template n’ont pas été copiés dans LITD.
- **Runner reproductible :** `qualification/hollowbrook/session_runner.gd` et `qualification/hollowbrook/session_runner.tscn`. Commande : `godot --verbose --headless --path <archive Hollowbrook> res://qualification/hollowbrook/session_runner.tscn`.

### Adaptation temporaire à l’inventaire LITD

Le prototype est une fixture jetable autour de l’API du composant Inventory Kit, pas une intégration dans le jeu LITD. Il adapte les sept catégories documentées à des types de slots techniques du kit : armor→body, helmet→head, gloves→hands, leggings→legs, boots→feet, necklace→amulet, ring→ring. Il utilise un conteneur grille 4×3 (12 cellules) conforme à la capacité initiale LITD indiquée au document maître. La géométrie 4×3 et un seul emplacement par catégorie sont des choix de fixture uniquement ; le nombre d’anneaux n’est pas fixé par cette expérience.

| Contrôle / métrique | Résultat observé |
|---|---:|
| Définitions de fixture valides | 12 / 12 |
| Ajouts dans le sac de 12 cellules | 12 / 12 |
| Refus du 13e ajout quand le sac est plein | PASS |
| Refus de placer les bottes dans le slot armure | PASS, sans transfert |
| Équipement par les 7 mappings | 7 / 7 |
| Conservation des objets pendant équipement / retour | PASS |
| Jeu de données métier LITD utilisé | non ; identifiants synthétiques `fixture_*` |
| Bonus numériques, UI de production et persistance ajoutés | aucun |

Benchmark du transfert équipement/retour. Chaque ligne est la médiane de cinq lots de 1 000 paires d’opérations dans un processus Godot distinct. Le chemin « API kit » appelle `IKEquipment.equip_from/unequip`; le chemin témoin appelle le transfert direct de `IKContainer` sur les mêmes deux conteneurs et le même slot.

| Processus | API équipement du kit, µs / 1 000 paires | Transfert direct, µs / 1 000 paires | Ratio |
|---:|---:|---:|---:|
| 1 | 140,44 | 119,41 | 1,176× |
| 2 | 140,47 | 137,20 | 1,024× |
| 3 | 147,72 | 137,75 | 1,072× |
| 4 | 134,36 | 131,60 | 1,021× |
| 5 | 133,85 | 126,94 | 1,054× |
| Médiane des ratios | — | — | **1,054×** |

Cette mesure CPU/headless suggère environ 5,4 % de surcoût médian pour l’abstraction de l’équipement dans cette micro-boucle, avec un ratio variant de 1,021× à 1,176× entre processus. Ce résultat n’est pas une mesure de FPS, de temps d’écran ni d’impact joueur ; la variabilité impose de ne pas en tirer de conclusion d’optimisation. Ce travail ne mesure pas le temps humain d’intégration (chronométrage absent) et ne qualifie pas les données canoniques, les règles de poids, de durabilité, de vente/forge ou les sauvegardes SQLite.

- **Prototype et commande :** `qualification/hollowbrook/equipment_adapter.gd`, `qualification/hollowbrook/equipment_adapter.tscn`; `godot --verbose --headless --path <archive Hollowbrook> res://qualification/hollowbrook/equipment_adapter.tscn`.
- **Persistance :** la session utilise la sauvegarde existante de Hollowbrook pour son propre parcours. Le prototype d’inventaire ne crée pas de système de sauvegarde et ne remplace ni le SaveManager LITD ni SQLite.
- **Sources techniques déjà consultées :** [documentation officielle Godot 4.7 sur la ligne de commande et le mode headless](https://docs.godotengine.org/en/4.7/tutorials/editor/command_line_tutorial.html) ; documentation locale fournie dans l’archive, `addons/inventory_kit/docs/core_api.md` et `addons/inventory_kit/pro/nodes/equipment.gd`. Les sources et l’archive restent celles du candidat étudié ; aucun composant n’est adopté.

### État mis à jour

- **Deux priorités exécutées : 🟢 TERMINÉ / VALIDÉ** pour la session scriptée à fermeture normale et pour les invariants de fixture/benchmark d’API. Les runners et les journaux locaux détaillés sont disponibles ; les résultats résumés sont consignés ici.
- **Qualification globale Hollowbrook : 🟡 À CONSOLIDER — 85 % (estimation de progression)**. Restent notamment la mesure sur matériel graphique, une observation humaine du parcours, la substitution des données métier LITD et une intégration de boucle LITD complète, la comparaison expérimentale avec ORK et le chronométrage réel du travail d’adaptation.
- **Projet global LITD : À évaluer** ; cette étude ne fournit pas un pourcentage défendable pour le jeu complet.
- Pas de fusion dans `main`, de règle gameplay modifiée, d’achat, ni de changement du SaveManager/SQLite.
