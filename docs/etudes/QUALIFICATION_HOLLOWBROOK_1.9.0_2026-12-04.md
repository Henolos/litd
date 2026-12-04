# Qualification de Hollowbrook 2.5D 1.9.0 pour LITD

**Date de contrôle : 4 décembre 2026 (Europe/Paris).**  
**Statut : qualification documentaire et exécution automatisée réalisées ; décision d’intégration/migration non prise.**  
**Branche d’étude :** `research/hollowbrook-qualification-2026-12-04`, issue de `main` au commit `0554905bcfe6b9072be12d33876420ebabd30773`.  
**But :** évaluer si Hollowbrook et ses sept kits permettent d’accélérer LITD au point d’éviter une migration vers Unity + ORK 4.

## Conclusion exécutive

**Résultat : Hollowbrook est un bon corpus de référence et une source potentielle de modules à adapter, mais il n’est pas un socle directement réutilisable pour LITD.** L’import et les 88 tests annoncés passent avec Godot 4.7.2, et les sources sont restées inchangées. En revanche, la preuve actuelle ne mesure pas le gain réel en jours de développement et ne couvre ni une intégration dans LITD, ni le fonctionnement Windows, les performances, le rendu visuel ou les essais humains.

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
| Fermeture headless | Fuites RID/ObjectDB signalées au test et aussi au smoke test court | Cause non déterminée ; elles ne sont pas spécifiques au runner de tests. Résultat positif des assertions conservé, réserve de qualité runtime ouverte. |

Les journaux et manifeste locaux issus de cette exécution sont conservés dans le dossier de qualification de travail ; ils ne sont pas inclus dans le dépôt GitHub.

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

## Décision de qualification et prochaine étape

**Décision provisoire de cette étude :** conserver Hollowbrook comme référence source et candidat de prototypage ciblé ; ne pas intégrer de composant, ne pas remplacer SaveManager/SQLite, ne pas migrer de moteur sur la seule base de la présence de sept systèmes. Cette conclusion est limitée à la preuve obtenue ; elle n’est ni une validation d’intégration ni un arbitrage humain final d’architecture.

**Prochaine priorité pour quantifier le gain :** un prototype jetable, hors code de production, comparant un seul module métier pertinent (inventaire/équipement en premier) avec le modèle LITD : mêmes règles, mêmes scénarios contractuels, temps d’adaptation mesuré, code et tests nécessaires, puis contrôle de réversibilité. En parallèle, isoler la source des fuites headless et effectuer une recette visuelle et Windows si l’évaluation pratique le justifie. Aucun de ces travaux n’est réalisé dans cette phase.

**Aucune modification de gameplay, intégration dans le projet, mise à jour de `main`, PR, fusion ou migration n’a été effectuée.**

## État et suivi

- **Chantier actuel — qualification Hollowbrook : 🟡 À CONSOLIDER.**
- **Avancement du chantier actuel : 80 % (estimation)** — cadrage documentaire, archivage/intégrité, licences, import et tests annoncés vérifiés ; comparaison fonctionnelle initiale réalisée. Reste à quantifier le gain par prototype LITD, analyser les fuites, vérifier visuellement et tester Windows.
- **Avancement du projet LITD global : À évaluer** — cette étude isolée ne mesure pas l’avancement total du jeu.
- **Blocages :** aucun pour la phase d’étude documentaire/exécution. Les preuves de Windows, rendu, performance, session jouable humaine, intégration et gain en temps restent absentes.
- **Risques résiduels :** avertissements de fermeture Godot non diagnostiqués ; absence de test Windows/graphique ; conditions spécifiques aux assets UI ; gain réel non mesuré ; état d’ORK/Godot et tarifs à re-vérifier avant un choix d’achat.
