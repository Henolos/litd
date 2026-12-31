# Qualification de Hollowbrook 2.5D 1.9.0 pour LITD

**Date de contrôle : 4 décembre 2026 (Europe/Paris).**  
**Statut : qualification documentaire et exécution automatisée réalisées ; décision d’intégration/migration non prise.**  
**Branche d’étude :** `research/hollowbrook-qualification-2026-12-04`, issue de `main` au commit `0554905bcfe6b9072be12d33876420ebabd30773`.  
**But :** évaluer si Hollowbrook et ses sept kits permettent d’accélérer LITD au point d’éviter une migration vers Unity + ORK 4.

## Conclusion exécutive

**Résultat : Hollowbrook est un bon corpus de référence et une source potentielle de modules à adapter, mais il n’est pas un socle directement réutilisable pour LITD.** L’import et les 88 tests annoncés passent avec Godot 4.7.2, et les sources sont restées inchangées. La preuve actuelle mesure seulement un proxy court de scène principale en headless ; elle ne mesure ni les performances graphiques ni le gain en jours de développement. Elle ne couvre pas l’intégration dans LITD, l’exécution native Windows, le rendu natif ou les essais humains.

**Recommandation provisoire : poursuivre LITD sous Godot et ne pas migrer vers Unity + ORK sur la seule base de cette étude.** Cette recommandation est une inférence : LITD vise déjà Godot 4.7.x et Hollowbrook passe son test initial sur Godot 4.7.2, tandis que la documentation officielle d’ORK décrit ORK 4 comme disponible pour Unity et présente Godot comme une prise en charge future. Cela ne démontre ni l’équivalence d’ORK avec les besoins de LITD ni l’absence d’avantage de Unity après prototype. Il faut mesurer les modules séparément avant toute décision d’architecture.

## Périmètre et méthode

1. Lecture de `AGENTS.md`, de la méthode V2.3 et de son guide, du document maître et des PR ouvertes du dépôt LITD.
2. Recherche de branche/PR Hollowbrook existante : aucune trouvée avant la création de cette branche dédiée. Aucun changement de `main` ou des autres PR.
3. Téléchargement gratuit de l’archive complète 1.9.0 depuis la page itch.io officielle ; aucun paiement ni pourboire.
4. Conservation de l’archive originale, empreinte SHA-256, test ZIP et inventaire avant extraction.
5. Contrôle des licences présentes et des dépendances natives identifiables dans l’archive.
6. Import à froid, puis exécution inchangée du projet et de la suite annoncée avec Godot headless.
7. Comparaison documentaire ciblée avec les contraintes de combat et de sauvegarde déjà établies pour LITD, ainsi qu’avec l’option Unity + ORK 4.

## Artefact et intégrité

- Archive : `rpg-template-25d-godot-full-1.9.0.zip`, 24 665 300 octets.
- SHA-256 : `dce5216d1103c014e2f8f15aa3610bc7091ff6df33903016077fe92823fe2bd8`.
- Résultat `unzip -t` : aucune erreur.
- Inventaire : 1 965 entrées, dont 1 875 fichiers, 32 470 118 octets décompressés.
- Contrôles de sûreté ZIP : aucun chemin de sortie du dossier, nom dupliqué, lien symbolique ou fichier chiffré détecté.
- L’archive originale est conservée séparément ; l’extraction de travail est sous `qualification/hollowbrook/work/unmodified`. L’archive a également été conservée dans la bibliothèque privée sous son nom exact. Elle n’est pas ajoutée au dépôt public.
- Le manifeste SHA-256 des 1 875 fichiers extraits a été comparé après import et après tests : `missing=[]`, `changed=[]`, `new_non_cache_files=[]`. L’import a créé le cache Godot attendu sous `.godot`, sans modification de fichiers source.

## Import et tests

| Contrôle | Résultat observé | Limite |
|---|---|---|
| Moteur | Godot 4.7.2 stable officiel (`ed1daf0bf`) | La compatibilité minimale déclarée par le projet est Godot 4.5 ; seul 4.7.2 a été testé ici. |
| Import froid éditeur/headless | Code retour 0 ; aucune erreur ou alerte d’import relevée | Pas d’ouverture graphique ni de contrôle visuel des scènes importées. |
| Tests annoncés | **88 réussis, 0 échoué**, 31,321 s ; code retour 0 | Ces tests sont ceux du projet Hollowbrook, pas une recette des besoins LITD. |
| Démarrage de la scène principale | Smoke test headless arrêté après cinq secondes, code retour 0 | N’atteste pas une session jouable complète ni le rendu à l’écran. |
| Fermeture headless | La scène minimale de pêche avec la source d’origine reproduit 3 objets ObjectDB (1 Node3D, 2 MeshInstance3D) et 2 RIDs de rendu ; la scène vide n’en reproduit aucun. Après le premier correctif uniquement (état intermédiaire, avant retrait du Label inutilisé), ces objets n’apparaissent plus sur la scène isolée. | Dans ce même état intermédiaire, la suite complète passe 88/88 mais la fermeture signale encore des ressources ObjectDB/RID, notamment Image, ImageTexture, FontFile, StyleBox et Label. La cause Label a ensuite été isolée et corrigée dans la copie diagnostique ; la vérification finale après les deux correctifs est décrite ci-dessous. |

Les journaux et manifeste locaux issus de cette exécution sont conservés dans le dossier de qualification de travail ; ils ne sont pas inclus dans le dépôt GitHub.

## Diagnostic des fuites headless — causes identifiées et corrections expérimentales

### Cause A — canne et flotteur de pêche

- Reproduction originale : avec Godot 4.7.2 stable (ed1daf0bf), la scène vide arrêtée après 2 s ne produit pas ces alertes. Une scène minimale avec RpgFishingSpot et le code original reproduit 3 objets ObjectDB (un Node3D et deux MeshInstance3D), 2 RIDs RendererSceneCull Instance, et les erreurs de chemin associées aux nœuds orphelins.
- Cause exacte, game/world/fishing_spot.gd, déclarations originales vers les lignes 36–38 : _float, _rod et _line sont construits avec .new() à l’instanciation du script. _build_tackle() remplace ensuite les trois références par trois autres objets et ne rattache à _built que ces derniers. Les trois premières instances restent orphelines ; les MeshInstance3D ont également créé les deux RIDs rapportés.
- Correction locale : champs typés sans initialiseur (var _float: Node3D, var _rod: MeshInstance3D, var _line: MeshInstance3D). _build_tackle() crée chaque objet une seule fois et l’ajoute à _built. Après ce changement, la scène de pêche isolée ne signale plus ces trois objets/RIDs.

### Cause B — Label inutilisé dans l’interface

- Avant correction de ce second point, les avertissements résiduels ne venaient pas des données d’objets : le test unitaire isolé fishing_items_are_in_the_database ne signalait aucun ObjectDB/RID. Les groupes qui créent l’interface ou Main produisaient les alertes ; mine et day_night n’en produisaient pas.
- La réduction à un seul test confirme la source : test_main_title donnait 24 ObjectDB; le test de pêche traversant Main/UI en donnait 45. Dans game/ui/game_ui.gd, la déclaration var _slots_title := Label.new() (vers la ligne 36) créait un Label jamais lu, jamais ajouté comme enfant et jamais libéré. Un diagnostic de déconnexion des signaux Game n’a rien changé, ce qui a écarté l’hypothèse des callbacks persistants.
- Correction locale : suppression de cette déclaration inutilisée. Le test_main_title retombe à zéro ObjectDB/RID ; le test de pêche traversant Main/UI retombe également à zéro. Cette instance de Label retenait aussi des ressources associées au thème et au rendu, ce qui explique que les diagnostics initiaux énuméraient plusieurs objets et RIDs autour d’un seul nœud orphelin.
- Le diagnostic de groupes puis de tests individuels a isolé ces causes sans modifier le runner publié. Les expériences ad hoc (filtrage de méthodes, test de déconnexion des signaux, scènes temporaires) n’existent que dans la copie locale et ont été retirées/restaurées avant la suite complète.

### Vérification après les deux corrections

- Copie de diagnostic basée sur l’archive originale, Godot 4.7.2 ; import headless réussi.
- Commande du test runner d’origine : godot --headless --verbose --path hollowbrook-audit res://tests/rpg/run_tests.tscn
- Résultat : **88 réussis, 0 échoué, 31,775 s**, code retour 0. Aucun message WARNING ou ERROR contenant ObjectDB ou RID n’apparaît à la fermeture. Godot verbose affiche encore des lignes « Orphan StringName » pour noms/types internés ; ce sont des sorties distinctes, sans avertissement ObjectDB ni RID dans cette exécution.
- Avant suppression de _slots_title, le runner complet après correction de pêche affichait 139 ObjectDB et plusieurs RIDs (29 CanvasItem, 18 DummyTexture, 5 ShapedTextDataAdvanced, 3 FontAdvanced). Après les deux corrections, ces avertissements disparaissent du runner complet.
- L’archive ZIP originale SHA-256 dce5216d1103c014e2f8f15aa3610bc7091ff6df33903016077fe92823fe2bd8 est intacte. Les deux correctifs ne sont appliqués qu’à l’extraction de diagnostic. Aucune source Hollowbrook dans GitHub ni aucun fichier de gameplay LITD n’a été modifié.
- Conclusion circonscrite : les fuites ObjectDB/RID observées aux essais headless ont été reproduites, attribuées et supprimées dans la copie de travail, avec 88/88 tests toujours verts. Cela ne qualifie pas les performances sur une longue session, le rendu graphique, Windows ni l’absence absolue de fuite dans chaque scène.

### Journaux et référence primaire

- Journaux locaux : /tmp/hollowbrook-empty.log, /tmp/hollowbrook-fishing.log (avant correction), /tmp/hollowbrook-fishing-fixed.log, /tmp/hb-group-*.log, /tmp/hb-one-*.log, /tmp/hb-probe-*.log, /tmp/hb-all-tests-after-two-fixes.log. Les journaux et scènes temporaires ne sont pas ajoutés au dépôt.
- Référence primaire : [Nodes and scene instances — Godot 4.7](https://docs.godotengine.org/en/4.7/tutorials/scripting/nodes_and_scene_instances.html) — créer des nœuds avec new(), les rattacher explicitement à leur parent, et les libérer avec free()/queue_free(); libérer un parent libère ses enfants. Cela explique les deux causes : objets initiaux perdus, et nœud non-parenté jamais rattaché à un propriétaire qui le libère.

## Licences et dépendances

- Le dépôt annonce le code du template sous MIT ; les sept kits intégrés contiennent chacun leur notice MIT.
- Les modèles, animations et portraits KayKit sont annoncés CC0 et crédités dans `CREDITS.md`.
- Les interfaces et icônes d’objets relèvent d’une notice distincte : usage autorisé dans un jeu, y compris commercial, mais pas de revente ni de redistribution autonomes. Elles ne doivent pas être reprises comme banque d’assets autonome.
- Les notices de licence des kits et de l’art sont conservées dans l’archive ; Godot lui-même est sous MIT.
- Aucun binaire natif `.gdextension`, `.dll`, `.so` ou `.dylib`, ni fichier de police, n’a été repéré dans l’archive. Cela réduit le risque de dépendance native cachée mais ne remplace pas un audit juridique formel ni un inventaire exhaustif des droits de chaque élément.
- Mesure prudente : conserver les notices, l’attribution demandée et les conditions propres aux icônes/interface si du code ou des ressources sont adaptés.

Références : [page officielle itch.io de Hollowbrook](https://elliottfhotmailfr.itch.io/rpg-template-25d-godot), [notice KayKit](https://kaylousberg.com/game-assets), [licence de Godot](https://godotengine.org/license/).

## Adéquation des sept composants

| Composant | Valeur potentielle pour LITD | Écart ou travail d’adaptation |
|---|---|---|
| Inventaire et équipement | Structures d’objets, conteneurs, équipement et transactions d’inventaire ; composant le plus susceptible d’inspirer un prototype ciblé. | Il faut vérifier tous les invariants propres à LITD, ses emplacements d’équipement et les interactions avec les règles persistantes avant réemploi. |
| Combat au tour par tour | Séparation partielle entre règles, événements et vue de combat ; patterns d’intégration et effets/états. | Le Battle Kit ordonnance les actions selon la vitesse (prochain tour calculé à partir de la vitesse), alors que LITD a validé des rounds fixes de quatre héros, des rangs, des portées et un déplacement consommant une action. Réécriture/adaptation importante ; ne pas substituer son moteur tel quel. |
| Fabrication | Boucle recettes/intrants/récompenses réutilisable comme exemple. | Économie, progression, recettes et invariants doivent être remappés aux données LITD. |
| Quêtes | États, objectifs, chaînes, échéances et signalements offrent un modèle utile. | Il faut vérifier les conditions de persistance et les règles de quêtes de LITD ; le kit s’appuie sur l’Inventaire pour les remises. |
| Boutique | Exemple d’interface et d’échanges connecté à l’inventaire. | Les règles économiques et l’interface de LITD ne sont pas validées par les tests du template. |
| Arbre de compétences | Exemple de nœuds, coûts et déblocages. | L’arbre de LITD et ses règles de succession/progression sont spécifiques et ne sont pas démontrés compatibles. |
| Succès | Système périphérique simple à comparer. | Peu critique pour décider du moteur ; critères et persistance propres à LITD à examiner. |

Le jeu fourni est un RPG isométrique 3D complet. Son rendu low-poly KayKit ne correspond pas à la direction artistique sino-gothico-dark fantasy de LITD ni au combat 2D avec relief. Le code métier peut éventuellement être étudié séparément de la présentation ; cette séparation n’est pas une preuve de compatibilité visuelle.

### Sauvegardes : incompatibilité de principe à respecter

Hollowbrook enregistre l’état de jeu dans un fichier JSON et les objets dans un autre fichier JSON. Le fichier d’inventaire utilise une écriture avec fichier temporaire, secours et empreinte ; toutefois, la sauvegarde globale écrit les deux parties séparément. Cela ne fournit pas une transaction atomique commune entre progression et objets.

LITD a déjà validé la direction SQLite et possède des exigences de transactions durables, invariants métier, reconstruction idempotente et migrations versionnées. **Ne pas réutiliser le système de sauvegarde Hollowbrook pour LITD.** Les tests 88/88 ne qualifient pas les garanties de sauvegarde de LITD.

## Comparaison avec Unity + ORK 4

- Le projet LITD cible déjà Godot 4.7.x ; l’archive s’importe et passe ses tests sous 4.7.2. L’écart de version moteur ne constitue donc pas, à lui seul, un motif de migration.
- La documentation ORK consultée présente ORK 4 comme un framework RPG Unity et indique que le support d’autres moteurs, notamment Godot, est prévu pour plus tard. Le support Godot n’est donc pas une option immédiatement confirmée par cette source au 4 décembre 2026.
- ORK offre sur le papier davantage de systèmes de RPG et de styles de combat paramétrables, mais aucune expérimentation LITD n’a été menée avec Unity/ORK dans cette qualification. Son temps de prise en main, son coût à la date d’achat, les coûts Unity applicables au projet et le coût de migration restent à comparer au moment où cette décision serait réouverte.
- Aucun coût total ni gain en jours n’est avancé : les tarifs et conditions doivent être re-vérifiés avant achat, et le gain n’a pas été mesuré.

Références officielles consultées : [ORK 4.0.0](https://orkframework.com/release/ork-framework-4-0-0/), [FAQ/support ORK 4](https://orkframework.com/ork-4-beta/), [téléchargements et licences ORK](https://orkframework.com/download/). Sources Hollowbrook : [fiche produit](https://elliottfhotmailfr.itch.io/rpg-template-25d-godot) et [journal 1.9.0 qui annonce 88 tests](https://elliottfhotmailfr.itch.io/rpg-template-25d-godot/devlog/1823483/rain-fog-and-thunderstorms-rpg-template-25d-19).

## Rendu, exécution Windows et performances

### Contrôle visuel

- La capture par --headless --write-movie a échoué avec le renderer Dummy : Godot a signalé Parameter "t" is null dans le stockage de textures factices et aucun fichier image n’a été produit. Ce mode headless n’est donc pas une preuve du rendu graphique.
- La démo officielle du fournisseur (https://banc-essai.site-testeurs.workers.dev/rpg-template-25d/) s’intègre dans la page et démarre son iframe. Le jeu affiche ensuite l’erreur Godot « WebGL2 … missing » dans le navigateur courant. **Le rendu et le parcours de jeu ne sont pas qualifiés** ; cette erreur caractérise l’environnement WebGL2 du navigateur, sans établir un défaut du build natif.

### Windows

- **Aucune exécution Windows native n’a été réalisée.** L’environnement de travail est Linux sans Wine/Windows ; le dépôt source du prototype n’est pas présent dans cette session. Le workflow LITD nommé Windows vérifié précédemment exporte un EXE/PCK depuis un conteneur Linux : cette exportation ne prouve pas l’exécution du projet Hollowbrook sous Windows. Les runners Windows GitHub existent, mais le ZIP source privé n’est pas dans le dépôt et n’a pas été transmis à une exécution CI. Ne pas interpréter le succès du test Linux comme validation Windows.
- GitHub documente des runners Windows x64 standard ; leur existence rend un futur test CI faisable si un transfert d’archive autorisé et traçable est mis en place. Aucun workflow ni artefact n’a été ajouté ici.

### Mesure headless reproductible

Protocole : Godot 4.7.2, démarrage de la scène principale game/main.tscn, arrêt après 600 frames, trois répétitions par copie ; import préalable réalisé sur la copie pristine. Temps mural par chronomètre monotone Python ; pic RSS échantillonné dans /proc toutes les 5 ms. Les résultats décrivent **le démarrage et la logique de la scène principale en mode headless**, pas des FPS graphiques ni le gameplay complet.

| Copie testée | Médiane temps | Débit logique indicatif | Pic RSS médian | Diagnostics Godot |
|---|---:|---:|---:|---:|
| Archive pristine importée | 5,477 s | 109,6 frames/s | ~190 688 KiB | 5 fuites/alertes à la fermeture |
| Copie de diagnostic avec les 2 corrections expérimentales | 5,568 s | 107,8 frames/s | ~190 816 KiB | 0 WARNING/ERROR |

Écart observé : +1,7 % de temps et +0,07 % de RSS sur la copie corrigée ; avec trois répétitions, une seule machine et des mesures RSS échantillonnées, cet écart **n’est pas une preuve de régression de performance**. Les deux valeurs sont compatibles avec un démarrage et une consommation mémoire proches dans ce protocole. Les 88 tests natifs passent aussi sur l’archive pristine (30,234 s, 0 échec), mais terminent avec 29 RIDs CanvasItem, 356 instances ObjectDB et les allocations RID indiquées dans le journal ; dans la copie diagnostique après corrections, 88/88 passent (31,775 s) sans avertissement ObjectDB/RID. Les correctifs demeurent expérimentaux et la ZIP originale reste intacte.

Sources techniques consultées : [Godot 4.7 — ligne de commande et mode headless](https://docs.godotengine.org/en/4.7/tutorials/editor/command_line_tutorial.html), [Godot 4.7 — création de captures vidéo](https://docs.godotengine.org/en/4.7/tutorials/animation/creating_movies.html), [GitHub — runners hébergés](https://docs.github.com/en/actions/reference/runners/github-hosted-runners), [démo officielle Hollowbrook 2.5D](https://banc-essai.site-testeurs.workers.dev/rpg-template-25d/).


## Vérifications natives Windows et origine des fuites — 2026-12-05

- **Workflow isolé :** `.github/workflows/hollowbrook-windows-qualification.yml`, branche `research/hollowbrook-qualification-2026-12-04`, PR [#692](https://github.com/Henolos/litd/pull/692). Exécution [47500082201](https://github.com/Henolos/litd/actions/runs/47500082201), job `145611893668`, commit `0ee1b2599191df6384df9a6deb5b9f8abf3f06d7` : succès. Le runner récupère l’archive gratuite via la page officielle, vérifie son SHA-256 et sa taille, puis vérifie l’archive officielle Godot 4.7.2 avant de lancer les tests. Le ZIP Hollowbrook n’est pas placé dans le dépôt ni dans l’artefact.
- **Archive intacte, Windows Server 2022 :** import réussi ; suite native **88 réussis, 0 échoué** (36,295 ms). À la fermeture du processus de tests, le journal signale **29 RIDs CanvasItem et 356 objets ObjectDB**.
- **Répétabilité CI :** le workflow final [47500874122](https://github.com/Henolos/litd/actions/runs/47500874122) a échoué à sa première tentative sur deux assertions de dialogue/focus de `test_gamepad` (87/88), puis a réussi à **88/88** à la tentative 2 (31,385 ms). Le run complet précédent [47500082201](https://github.com/Henolos/litd/actions/runs/47500082201) avait aussi réussi à 88/88. Les dix fichiers isolés passent ; l’échec du premier essai est donc enregistré comme intermittence de test UI sous Windows, non corrigée et non assimilée aux fuites.
- **Copie temporaire corrigée, Windows :** les deux changements diagnostiques déjà contrôlés sous Linux (supprimer les trois nœuds initiaux remplacés dans `game/world/fishing_spot.gd`, puis le `Label.new()` inutilisé dans `game/ui/game_ui.gd`) conservent **88/88** tests et éliminent les fuites RID ; il reste **2 instances ObjectDB**. Le mode verbeux les identifie comme `AudioStreamWAV` et `AudioStreamPlaybackWAV`. C’est une réduction observée, pas une résolution intégrale.
- **Localisation du résidu :** le fichier `test_settings.gd` isolé passe **7/7** sans avertissement. Les dix fichiers de test isolés passent sans fuite par fichier ; le résidu n’est donc pas reproduit par une suite seule et apparaît dans le processus qui exécute la suite combinée. Les traces pointent vers des objets audio WAV, mais l’interaction précise qui les conserve entre tests n’est pas encore attribuée à une ligne. Le chantier « fuites » reste **🟡 À CONSOLIDER**, sans réouverture d’audit général.
- **Capture graphique native :** trois images PNG en 1280×720 montrent visiblement l’écran titre et son menu. Godot utilise ANGLE/Direct3D sur le périphérique logiciel **Microsoft Basic Render Driver** ; les temps de cette session ne mesurent donc pas les performances d’un GPU matériel. La fermeture après trois images signale encore des ressources GL/ObjectDB ; cette capture courte ne permet pas de trancher si elles subsisteraient pendant une fermeture normale après une session jouée.
- **Artefacts :** [run 47500082201](https://github.com/Henolos/litd/actions/runs/47500082201/artifacts/15924910455), SHA-256 `89e4b613e0a44df66a83cf16154809feef2df750d95f572c56a5510bc50298c8`, et [tentative 2 du run 47500874122](https://github.com/Henolos/litd/actions/runs/47500874122/artifacts/15924618576), SHA-256 `81d1cfa071b22823dbf3a2accb372b26e2fb708d2917a3c01e67ab3594273a90` ; expiration le 12 décembre 2026. Ils contiennent les journaux, les traces verbeuses et les PNG `hollowbrook-title00000000.png` à `00000002.png`, mais pas l’archive source.
- **Portée :** l’exécution Windows et le rendu visible de l’écran titre sont vérifiés. La compatibilité Windows de cette suite et une capture d’interface passent ; la jouabilité complète, l’usage interactif, les performances matérielles, le test d’une longue session et l’intégration d’un module LITD restent à faire. La démo WebGL dans le navigateur courant reste bloquée par l’absence de WebGL2, mais ce blocage ne s’applique plus à la capture native Windows.

## Décision de qualification et prochaine étape

**Décision provisoire de cette étude :** conserver Hollowbrook comme référence source et candidat de prototypage ciblé ; ne pas intégrer de composant, ne pas remplacer SaveManager/SQLite, ne pas migrer de moteur sur la seule base de la présence de sept systèmes. Cette conclusion est limitée à la preuve obtenue ; elle n’est ni une validation d’intégration ni un arbitrage humain final d’architecture.

**Prochaine priorité pour quantifier le gain :** un prototype jetable, hors code de production, comparant un seul module métier pertinent (inventaire/équipement en premier) avec le modèle LITD : mêmes règles, mêmes scénarios contractuels, temps d’adaptation mesuré, code et tests nécessaires, puis contrôle de réversibilité. Les deux causes principales des avertissements headless sont reproduites et corrigées dans une copie temporaire. La validation Windows et une capture graphique native sont maintenant réalisées (détails ci-dessous) ; elles ne constituent pas encore une session jouable complète ni une mesure de performances matérielles.

**Aucune modification de gameplay, intégration dans le projet, mise à jour de `main` ou migration n’a été effectuée.** La PR dédiée [#692](https://github.com/Henolos/litd/pull/692) est ouverte en brouillon et non fusionnée ; elle ne contient que les mises à jour documentaires.

## État et suivi

- **Chantier actuel — qualification Hollowbrook : 🟡 À CONSOLIDER.**
- **Avancement du chantier actuel : 80 % (estimation conservée)** — cadrage documentaire, archivage/intégrité, licences, import et tests annoncés vérifiés ; comparaison fonctionnelle initiale réalisée. Le rendu visible et l’exécution automatisée Windows sont réalisés ; restent une session jouable complète, la résolution des deux références ObjectDB audio, les performances sur matériel graphique et le gain mesuré par prototype LITD.
- **Avancement du projet LITD global : À évaluer** — cette étude isolée ne mesure pas l’avancement total du jeu.
- **Blocages :** aucun pour la phase d’étude documentaire/exécution. Une mesure de performances headless limitée existe ; les performances sur GPU matériel, la session jouable humaine, l’intégration et le gain en temps restent non qualifiés ; deux instances audio ObjectDB persistent après la suite combinée corrigée.
- **Risques résiduels :** les deux correctifs sont uniquement expérimentaux et ne sont pas appliqués au template distribué ; résidu de deux objets audio après suite combinée, RIDs lors de l’arrêt de la capture après trois images, absence de longue session et de benchmark GPU ; conditions spécifiques aux assets UI ; gain réel non mesuré ; état d’ORK/Godot et tarifs à re-vérifier avant un choix d’achat.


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


## Vérification des jeux de données LITD disponibles — 2026-12-05

Contrôle en lecture seule de `main` au commit `deeb2c24b04c83f4df10023e0342208cb7394d53` afin de déterminer si le prototype pouvait être alimenté avec des données existantes :

- `data/equipment.json` : 27 objets ; 24 portent `test_level: true`. Classes renseignées : `occultist`, `breaker`, `vestal`, `watcher` et valeurs vides ; types de slot présents : `weapon`, `armor`, `ring`, `necklace`.
- `data/equipment_starting_quartet.json` : 9 objets et 9 `test_level: true`, pour les classes `duelist`, `mystic` et `surgeon`.
- `data/heroes.json` : 4 personnages, tous avec `canon_status: canonical_hero_not_in_starting_roster`.

Ces fichiers ne sont donc pas une source fiable de catalogue d’équipement final LITD1. Ils n’ont pas été copiés dans Hollowbrook ni utilisés dans le prototype. La fixture générique (IDs `fixture_*`, aucun bonus) reste le périmètre sûr pour cette mesure. Le chemin de remplacement progressif par les données canoniques est bloqué jusqu’à l’existence d’un catalogue LITD1 explicitement canonique ; aucune valeur ou règle n’a été inventée pour combler ce manque.


## État de la vérification Windows sur la révision des nouveaux runners

Les quatre scripts/scènes sont ajoutés à `qualification/hollowbrook/`, et le workflow Windows existant contient désormais une étape pour exécuter la session et l’adaptateur puis archiver leurs sorties. Le dernier contrôle PR #692 lit la tête `2beffa31aae6180e0c80f0166f524a79e4874a05` sans exécution Actions attachée à cette nouvelle révision. Les résultats actuellement vérifiés pour ces runners sont donc ceux de Godot 4.7.2 sous Linux headless, pas de Windows. La CI Windows antérieure (88/88 tests et titre graphique) demeure une preuve distincte. Ne pas étendre ces résultats à Windows avant un run de ces scripts.


## Comparaison de la fermeture normale : archive pristine / copie corrigée

La session a été rejouée dans une extraction neuve du ZIP original (l’archive elle-même reste inchangée et son SHA-256 est toujours `dce5216d1103c014e2f8f15aa3610bc7091ff6df33903016077fe92823fe2bd8`). Résultat de chaque parcours : 12/12 assertions fonctionnelles, combat gagné, XP/sac/équipement chargés et bouton « Quit » activé ; les deux processus retournent 0.

| Variante | Warnings / ressources à la fermeture après le bouton Quit |
|---|---|
| Extraction originale, sans corrections | 1 RID CanvasItem ; 67 objets ObjectDB ; 13 RIDs DummyTexture, 6 RIDs RendererSceneCull Instance, 1 RID FontAdvanced ; erreurs répétées « Cannot get path of node as it is not in a scene tree ». Le mode verbeux liste un Label détaché, des Node3D/MeshInstance3D sans chemin et leurs ressources Image/Texture/StyleBox. |
| Copie avec les deux correctifs diagnostiques déjà étudiés (allocations pêche retirées + Label inutilisé retiré) | Aucun message WARNING/ERROR ObjectDB/RID ou instance fuyante dans la fermeture de cette session. |

Le motif pristine est **compatible avec** les causes précédemment isolées (Label orphelin et nœuds de pêche alloués puis remplacés) ; le contrôle de cette route ne sépare pas à nouveau chaque modification individuellement. Il confirme que le parcours normal ne masque pas les fuites : le processus rend un code 0 tout en rapportant des ressources perdues. La copie corrigée ferme proprement cette session précise, mais la suite Windows combinée conserve toujours deux résidus audio `AudioStreamWAV` / `AudioStreamPlaybackWAV` ; cela interdit toute conclusion générale « sans fuite ».

Journaux locaux détaillés créés pendant l’essai : `/tmp/hollowbrook-pristine-session.log`, `/tmp/hollowbrook-session-normal-close.log`, `/tmp/hollowbrook-pristine-adapter.log`. Les fichiers instrumentés par le workflow de PR #692 seront conservés dans le futur artefact Actions une fois le runner Windows déclenché. Aucun correctif du template distribué n’a été réalisé.


### Vérification Actions après mise à jour des documents

Au contrôle final du 5 décembre, PR #692 est ouverte en brouillon, non fusionnée et la tête est `c143dc5119f9001e5ac479cb572be7f157c19549`. GitHub Actions ne retourne aucun run `pull_request` attaché à cette tête. La modification du workflow et des scripts n’a donc pas encore été exécutée sur le runner Windows via cette intégration. Les tests cités ci-dessus sont ceux du Godot local 4.7.2 sous Linux ; garder séparée la preuve CI Windows antérieure de 88/88 tests.


### Portée des mesures de performance

Godot distingue le profileur standard (scripts/physique) du profileur visuel qui mesure le coût du rendu, et recommande une résolution viewport identique pour comparer des captures de profiler. Le micro-benchmark ci-dessus ne mesure que des opérations de conteneur en headless ; il ne remplace ni profilage de rendu/GPU ni profilage de la boucle de jeu. Référence officielle : [Debugger panel / Visual Profiler, Godot 4.7](https://docs.godotengine.org/en/4.7/tutorials/scripting/debug/debugger_panel.html).
