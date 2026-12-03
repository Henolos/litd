# DEV-02-BENCH V1 — contrat initial
Validation utilisateur 2026-11-30 : principe et quatre candidats approuvés, SaveManager interdit de modification.
SQLite relationnel C domaine public (Godot-SQLite MIT), LMDB C B+ copy-on-write OpenLDAP Public License, redb Rust B+ copy-on-write MIT/Apache-2.0, journal Godot MIT + code Henolos et éventuelle interface native. SQLite maturité et contraintes SQL; LMDB écrivain unique et map size; redb checksums et sécurité mémoire; journal maîtrise mais durabilité à implémenter. Aucun vainqueur établi. Windows/Linux x86_64 Godot 4.7.2, écrivain unique, sync maximale, données synthétiques.
Sources https://sqlite.org/wal.html https://sqlite.org/cves.html https://github.com/LMDB/lmdb https://github.com/cberner/redb/releases https://docs.godotengine.org/en/stable/classes/class_fileaccess.html https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-flushfilebuffers
Audit initial : SQLite 3.51.3 corrige WAL-reset mais CVE-2026-119371 à 119379 et 119591 corrigées en 3.54.0 selon liste officielle; applicabilité à déterminer, 3.54.0 à auditer avant recette. FTS facultatif, SQL non fiable et fichiers malveillants à considérer. redb notes de release signalent rollback après réparation et corruptions : version exacte et correctifs à établir. LMDB et dépendances transitives audit non terminé. Aucun candidat admissible à ce stade.
## Matrice
A atomicité : normale, annulation, multiple, avant confirmation, pendant confirmation.
B persistance : arrêt processus, reboot OS, après confirmation, panne électrique simulée, barrières.
C corruption : tronqué, octets modifiés, registre, secours, disque plein.
D métier : mort, succession, unicité équipement, récompenses/maîtrise, RNG.
E intégrité : duplicata, révision, empreinte, restauration ancienne, ancrage.
F migration : 0.31 valide, incompatible, inconnues, interruption, source intacte.
G performance : léger, volumineux, longue campagne, récupération, croissance.
H intégration : chargement Godot, export, dépendances, reproductibilité, verrouillage.
40 scénarios x 4 x 2 = 320 cas avant répétitions. API open/begin/apply/commit/abort/recover/verify/backup/migrate.
Budget proposé 1/4/64/1024 KiB, 1000/10000/100000 historique, 10000 perf, 100 répétitions critiques; budget et pondérations à ratifier AVANT tests de sélection. Pondérations proposées 30/20/15/15/10/5/3/2 non validées. Aucun score final.
Critères éliminatoires : perte confirmée, résurrection, duplication, reroll, corruption silencieuse, migration destructive, rollback si ancrage subsiste, vulnérabilité critique applicable. Zéro tolérance dans modèle couvert; panne physique distincte d'arrêt processus. MC001 contrat, MC002 preuves, MC003 couverture et mutants, MC004 jalons préalables, MC005 continuité, MC006 changement stratégie, MC007 contrôleur indépendant et non IV&V, MC008 blocage clôture. Aucun changement moteur, fusion ou installation définitive.


## Run DEV02-SQLite isolated lab 24 — 2 décembre 2026

Référence : GitHub Actions run 46920207432, PR #669 head b3bbe6c4f8e69b3009bce8d887db40c0cf20d7f2, merge ref fc3a38ced7c456535cbf0268c1ae4c2eb1a96cac. Dix jobs terminés avec succès, sur Ubuntu 24.04 et Windows Server 2022. Ce résultat valide les smokes exécutés, pas le benchmark de sélection des 320 combinaisons prévues.

- **LMDB** : python-lmdb 3.0.0 installé par version épinglée ; BENCH_LMDB_LEDGER_SMOKE PASS sur les deux OS. Le smoke vérifie annulation, commit, réouverture, idempotence et refus d’un doublon conflictuel. Il ne couvre pas les scénarios complets ni un audit de dépendance avec empreinte binaire.
- **redb** : version 4.3.0 compilée puis exécutée sur les deux OS ; BENCH_REDB_SMOKE PASS. Vérification limitée à l’écriture confirmée, l’annulation, la réouverture et l’absence de l’événement annulé.
- **SQLite embarqué Godot** : construction réussie sur les deux OS ; l’extension rapporte SQLite 3.51.3. SQL-01/02/03/04/06 passent, avec WAL, synchronous=FULL, refus du chargement d’extensions, transaction, rollback, réouverture et integrity_check. Le contrôle sans extension réussit. L’import immédiat avec l’extension échoue encore (Linux exit -6 ; Windows exit 3221225477). L’import retardé et le smoke runtime passent. La cause du crash immédiat reste inconnue ; le script conserve le diagnostic sans faire échouer le job.
- **Journal natif Godot** : BENCH_GODOT_JOURNAL_SMOKE PASS sur les deux OS, pour une écriture/lecture et le refus d’une trame tronquée. Le flush Godot ne démontre pas la durabilité après panne physique.
- **Expériences Python SQLite** : SQLite 3.45.1 sur Ubuntu et 3.49.1 sur Windows ; les scénarios d’interruption logique donnent 20/20 par mode journal et par OS. Ce n’est pas le moteur SQLite 3.51.3 intégré à l’extension : ces mesures ne sont donc pas comparables aux performances du candidat empaqueté.

**Limites maintenues** : ces smokes ne sont pas les 40 scénarios communs x quatre technologies x deux OS. Les adaptateurs n’ont pas encore la même couverture sémantique ni un jeu de mesures/performance commun ; LMDB, redb et le journal natif ne sont pas évalués sur les mêmes scénarios métier. Aucun candidat n’est sélectionné. Ne pas fusionner et ne pas modifier le SaveManager. Prochaine priorité : diagnostiquer le crash d’import immédiat, puis exécuter une matrice commune avec résultats normalisés et preuve attachée à chaque scénario.

## Décision utilisateur — 2026-12-02 — option E
SQLite favori provisoire, avec journal métier dans la même base transactionnelle ; maintien des quatre candidats et du benchmark complet. Aucun avantage de score lié à cette préférence. Pondérations ratifiées A/B/C/D/E/F/G/H = 30/20/15/15/10/5/3/2 ; volumes ratifiés 1/4/64/1024 KiB, historiques 1000/10000/100000, 10000 opérations de performance, 100 répétitions critiques. Représentativité et seuils de performance à établir avant sélection. Critères éliminatoires maintenus. Aucun choix définitif, aucune fusion ni modification SaveManager autorisés par cette décision. Pilote initial partagé : tools/experiments/bench_common_initial.py ; couverture partielle SQLite/LMDB, à valider en CI et étendre aux autres candidats.


## Diagnostic local supplémentaire — Linux x86_64 — 2 décembre 2026

Référence de code : tête de la branche PR #669 `5dac4e8aa67334ebb6b074c6a42fbb8f568b3774`. Binaire Godot : 4.7.2 stable officiel, hash `ed1daf0bf001b61586d9930840f2f1394092c079`. Extension reconstruite depuis le commit épinglé par le script ; SHA-256 du binaire produit `b63796f1b4220893f4aa99a5b840940ea2df51b3f589772ef936bdd10bc8122a`.

- Projet témoin sans extension : import à froid PASS, code 0.
- Projet neuf avec GDExtension et import immédiat : reproduit le crash, code -6.
- Projet neuf avec `.godot/extension_list.cfg` précréé pour enregistrer l’extension : import PASS, code 0.
- Import avec `--frame-delay 1000` : PASS, code 0.
- Smoke runtime SQL : SQL-01/02/03/04/06 PASS ; marqueur `SQL_LAB_SMOKE_COMPLETE` observé.
- Le pilote commun `bench_common_initial.py` et les six tests de l’oracle passent pour SQLite Python et LMDB 3.0.0 sur Linux. SQLite Python local rapporte 3.53.1 ; cela ne valide pas SQLite 3.51.3 embarqué dans l’extension.
- Smoke du journal natif Godot : PASS sur Linux avec Godot 4.7.2 officiel.
- Smoke redb local non exécuté : `cargo` absent de l’environnement local. Ses résultats CI du run 24 restent des smokes isolés.

Ce diagnostic local reproduit le profil décrit dans le signalement Godot de génération de documentation GDExtension au premier import à froid. Il soutient la piste d’une course de cycle de vie, mais ne constitue pas une trace symbolisée de notre processus. Le contournement par `extension_list.cfg` est démontré uniquement sur Linux local et doit encore passer sur Windows dans CI. Il ne valide pas les scénarios complets de persistance ni la durabilité après panne physique.

**État du benchmark** : seuls les cas communs du pilote initial pour SQLite Python et LMDB sont exécutés ici. Ils ne représentent pas 40 scénarios, les quatre candidats et les deux systèmes. Aucun candidat n’est sélectionné ; aucune modification du SaveManager ni fusion n’a été effectuée.


## Run CI DEV-02 — run 28 — 2 décembre 2026

Référence : run GitHub Actions `46925752079`, commit `0353e39347e2a0c2d660d19025a2ebf7b781a632`. Les dix jobs ont réussi sur Ubuntu 24.04 et Windows Server 2022. Les journaux détaillés des deux jobs `candidate-build` confirment les mêmes constats sur les deux plateformes :

- contrôle sans GDExtension : `GODOT_CONTROL_EXIT 0` ;
- import à froid avec extension : crash reproduit (Linux `-6`, Windows `3221225477`) ;
- import après précréation de `.godot/extension_list.cfg` : `GODOT_PRESEEDED_IMPORT_EXIT 0` ;
- import avec `--frame-delay 1000` et smoke runtime : code 0 ; SQL-01/02/03/04/06 et `SQL_LAB_SMOKE_COMPLETE` présents dans les journaux des deux OS.

La mesure de confinement par préenregistrement est donc vérifiée sur Windows et Linux dans ce run. Elle n’élimine pas le crash à froid si le fichier de liste n’est pas préparé. Le run 28 exécute encore les smokes séparés : il ne couvre pas le pilote commun pour redb et le journal natif, ni les 40 scénarios x 4 candidats x 2 OS. Les quatre smokes candidats sont passés, mais aucune matrice commune de sélection n’est validée.

## Pilote commun de persistance — premier cas

Outil : `tools/experiments/bench_common_controller.py`. Le contrôleur lance le runner natif propre au candidat et exige le même marqueur canonique `BENCH_COMMON_PERSISTENCE_READBACK PASS a|0|death|h1|0` : écriture confirmée d’un événement synthétique, fermeture/réouverture et relecture exacte. Les runners vérifient en outre l’annulation de l’écriture secondaire lorsqu’ils disposent de cette opération.

Le workflow `.github/workflows/dev02-sqlite-lab.yml` appelle le contrôleur pour les quatre candidats dans sa matrice `ubuntu-24.04` / `windows-2022` : `sqlite-gdextension`, `lmdb`, `redb`, `godot-journal`. Les résultats de chaque job doivent contenir `BENCH_COMMON_CONTROLLER PASS <candidat>` et le marqueur canonique identique. Ce premier cas mesure uniquement la relecture persistante ; il ne valide pas les garanties de panne électrique ni les autres scénarios du contrat.

Vérifications locales sur Linux, code de travail dérivé de la tête précédente de cette branche : contrôleur LMDB 3.0.0 PASS ; contrôleur journal Godot 4.7.2 PASS ; contrôleur SQLite GDExtension Godot 4.7.2 PASS ; six tests de l’oracle PASS. Le binaire SQLite du candidat a été compilé et le smoke a inclus le cas commun. Le contrôleur redb est raccordé au programme Rust, mais n’a pas été exécuté localement car Cargo n’est pas installé ; son résultat reste à obtenir en CI. Ces essais locaux ne remplacent pas le résultat des jobs Windows.

**Périmètre restant** : le pilote commun ne couvre actuellement qu’un cas sur les 40 prévus. La validation croisée des quatre résultats sur Ubuntu et Windows, puis l’extension aux cas communs suivants, restent nécessaires. Aucun candidat n’est sélectionné ; aucune fusion ni modification du SaveManager n’est faite.


Implémentation du contrôleur commun et raccordement des quatre candidats : commit `ee0f6d6683ac044f23fea694a5611518a2bb78bd`. Ce commit conserve aussi l’interface batch native du journal ajoutée en parallèle ; résultats CI vérifiés ci-dessous.


### Résultats CI du pilote commun — état au 2 décembre 2026

Run PR GitHub Actions `46942886375`, tête `3616076bee55fa8281e8e45ceb29c42707b9d7ee`, workflow `.github/workflows/dev02-sqlite-lab.yml`, matrice Ubuntu 24.04 / Windows Server 2022.

- **LMDB 3.0.0** : le contrôleur commun et le smoke initial ont réussi sur les deux OS ; marqueur commun `BENCH_COMMON_PERSISTENCE_READBACK PASS a|0|death|h1|0`.
- **redb** : lockfile, arbre de dépendances, compilation et contrôleur commun ont réussi sur les deux OS ; même marqueur canonique.
- **Journal natif Godot 4.7.2** : contrôleur commun réussi sur les deux OS ; même marqueur canonique.
- **SQLite GDExtension** : le build et le contrôleur commun ont réussi sur Ubuntu 24.04 et Windows Server 2022. Les deux journaux comprennent `SQL_LAB_SMOKE_COMPLETE`, le contrôle d’import préenregistré à code 0 et le marqueur canonique.
- **Stockage/oracles existants** : les deux jobs Windows et Ubuntu du run PR se sont terminés avec succès. Six tests de l’oracle ont aussi été relancés localement et ont réussi.
- **État du run** : les dix jobs du run PR `46942886375` se sont terminés avec succès (run conclu `success`).

Le pilote valide un seul cas commun de relecture persistante, sur 40. Il ne valide ni les 320 combinaisons prévues (40 scénarios × 4 candidats × 2 OS), ni la durabilité après panne physique, ni une sélection de candidat. La répétition locale du contrôleur LMDB et du journal natif a également réussi sous Linux. Aucun changement du SaveManager ni aucune fusion n’ont été effectués.


### Extension commune — pilote 5 scénarios — 2 décembre 2026

Référence de code testée : tête PR #669 `68be58f56140435df8a67567edd04791ab49cd8a`. Run GitHub Actions `46954927799` : 10/10 jobs terminés avec succès sous Ubuntu 24.04 et Windows Server 2022. Les journaux des jobs candidats comprennent chacun les cinq marqueurs communs attendus et `BENCH_COMMON_CONTROLLER PASS` pour leur adaptateur.

Scénarios exécutés : (1) commit puis fermeture/réouverture et lecture exacte, (2) annulation invisible, (3) rejeu exact idempotent, (4) même identifiant avec contenu différent refusé sans altérer l’état confirmé, (5) saut de révision refusé sans altérer l’état confirmé. Les contrôles utilisent des données synthétiques et un stockage isolé.

- **SQLite GDExtension** : les cinq marqueurs passent sous Ubuntu et Windows avec Godot 4.7.2 et SQLite 3.51.3 ; les contrôles SQL-01/02/03/04/06 passent aussi. Le contrôle sans extension réussit. L’import à froid échoue toujours (Ubuntu code -6 ; Windows code 3221225477), consigné comme diagnostic non résolu ; l’import préenregistré retourne 0 et les smokes/runtime passent sur les deux OS.
- **LMDB** : contrôleur commun et pilote initial réussis sous Ubuntu et Windows, dépendance python-lmdb 3.0.0.
- **redb** : contrôleur commun réussi sous Ubuntu et Windows ; lockfile, arbre de dépendances et compilation verrouillée passent, version candidate 4.3.0.
- **Journal natif Godot** : contrôleur commun réussi sous Ubuntu et Windows avec Godot 4.7.2. Exécution locale additionnelle sous Linux : les cinq marqueurs et `BENCH_COMMON_INITIAL PASS godot`, code 0.

Cela représente les 40 cellules du pilote courant (5 scénarios × 4 adaptateurs × 2 OS), soit 12,5 % des 320 cellules prévues pour les 40 scénarios. La couverture commune doit encore être étendue de 5 à 40 scénarios. Ce pilote ne simule ni arrêt brutal du processus ni reboot, et ne valide pas la panne électrique réelle, les barrières physiques de synchronisation, la récupération après corruption, le gameplay, la migration ou la performance. Aucun candidat n’est sélectionné ; aucun changement du SaveManager et aucune fusion n’ont été réalisés. La PR #669 reste ouverte et en brouillon.


## Décision utilisateur — option C en complément de E — 2026-12-02

Validation explicite : « Je valide explicitement l’option C, en complément de l’option E. Enregistre cette décision dans le document maître et poursuis les travaux conformément à V2.3, sans validation intermédiaire inutile. »

Le contrôleur indépendant orchestre les scénarios communs et vérifie les résultats normalisés issus des exécutions natives. Les interfaces intermédiaires ne sont pas un objectif ; conserver celles qui apportent une utilité démontrée aux tests fonctionnels, sans imposer leur coût aux mesures de performance. Distinguer performance native et intégration Godot. Conserver les quatre candidats, les critères éliminatoires et les acquis de E ; aucune sélection définitive, fusion ou modification SaveManager. Les pondérations et budgets mentionnés comme ratifiés dans E nécessitent une preuve de validation explicite distincte avant sélection si celle-ci n'est pas retrouvée.

Avant de proposer les prochains choix liés à cette décision, effectuer une recherche Internet pertinente et présenter les sources consultées.

Priorité : étendre les cinq scénarios communs documentés aux 40 scénarios du contrat, avec résultats observés, identifiant du scénario, candidat, OS, version, commit et preuve CI. Ne pas assimiler un marqueur seul à une preuve indépendante. Réutiliser tools/experiments/bench_common_controller.py et bench_reference_oracle.py ; bench_common_initial.py reste un pilote fonctionnel. Le workflow existant est .github/workflows/dev02-sqlite-lab.yml. Les mesures de performance excluent les démarrages de processus intermédiaires sauf mesure explicite du coût d'intégration. Les 40 cellules documentées du pilote ne sont pas une qualification complète.


### Interruption de processus — implémentations en attente de qualification

- redb : `tools/experiments/bench_redb/src/main.rs`, commit `f779f277029d150d4743add62272032465d4b5ec`, arrêt interne avant/après commit et réouverture avec contrôle du registre, index et révision.
- LMDB et témoin SQLite Python : `tools/experiments/bench_common_initial.py`, commit `e58eb38ec72237d918d3352e9f22c6523c835454`, sous-processus avec os._exit, relecture et oracle indépendant, dix répétitions provisoires par phase, option 1..100.
- Journal Godot : `tools/experiments/bench_godot_journal.gd` (`4345b1a2f5f5c395f98ba0bfcba812a07ae44dff`) et `tools/experiments/run_godot_journal_lab.py` (`d357310c53d0481922c18ebd3d64f2d509de01ad`), arrêt externe au checkpoint et comparaison des événements récupérés.
- SQLite GDExtension : `tools/experiments/godot_sqlite_smoke.gd` (`f73ab0096f6871107ad70f9d14277bf6a1860fd9`) et `tools/experiments/build_sqlite_candidate.py` (`fed14e57f97f3ed095b198e7449fa7239419fe86`), arrêt externe, WAL/FULL, intégrité et comparaison des lignes.

Exécution via le contrôleur et workflow existants, sans nouvelle dépendance. Run `46960130262` : dix jobs réussis, six marqueurs d'atomicité LMDB/redb/journal directement consultés ; les deux journaux SQLite restent à inspecter. Run `46963605943` sur `fed14e57f97f3ed095b198e7449fa7239419fe86` en file d'attente lors du contrôle : aucune réussite des nouveaux tests revendiquée. Les mécanismes d'arrêt interne et externe ne sont pas équivalents ; harmonisation, répétitions critiques et interruption pendant écriture/commit restent ouvertes. Pas de preuve de panne électrique. Aucun changement SaveManager ni fusion.


### Fault injection — research and experimental scope (2026-12-03)

Primary references: https://www.sqlite.org/testing.html ; https://www.sqlite.org/vfs.html ; https://www.sqlite.org/atomiccommit.html ; https://github.com/LMDB/lmdb/blob/mdb.master3/libraries/liblmdb/lmdb.h ; https://lmdb.readthedocs.io/en/latest/ ; https://github.com/cberner/redb/blob/master/docs/design.md .
Separate process termination, interrupted I/O and persistent corruption. Use isolated copies, clean positive controls, exact independent ledger comparison, explicit error classification and bounded timeouts. Never score rejection of intentionally destroyed confirmed data as successful recovery. SQLite: native WAL fixtures and eventually version-matched VFS fault injection; LMDB: preserve sync/metasync and test copy-on-write page/metadata failure with version-matched instrumentation; redb: verify pinned StorageBackend API before instrumenting write/sync failures. No arbitrary shared file offsets or production modifications. Upstream documentation is architectural evidence, not proof of our pinned binaries. Godot prefix recovery commits 608425b and 5d118ab remain unqualified. No physical power-loss claim.


## Décision utilisateur — 2026-12-03 — sélection de SQLite

Validation explicite : « Je valide sqlite ».
SQLite devient l'architecture cible de LITD 1, avec journal métier dans la même base transactionnelle. Cette décision remplace le maintien du benchmark exhaustif des quatre candidats prévu par E et C, sans supprimer leurs acquis ni le contrôleur indépendant. LMDB, redb et journal natif Godot sont mis en réserve ; réouverture uniquement en cas d'échec éliminatoire de SQLite. La sélection architecturale ne constitue pas une qualification technique ni une autorisation de fusion ou de modification immédiate du SaveManager. Priorités : qualification de l'import à froid, atomicité et interruptions, récupération, intégrité, sauvegarde/restauration, migrations et performance représentative. Audits bornés aux risques nécessaires ; conserver preuves et emplacements. Avant de proposer les prochains choix liés à cette décision, effectuer une recherche Internet pertinente et présenter les sources consultées. Conserver les critères éliminatoires et les protections de V2.3. Les travaux comparatifs déjà présents ne sont pas supprimés.


## Run DEV02-SQLite isolated lab 25 — 3 décembre 2026

Référence : GitHub Actions run 47086072149 (run #102), PR #669, head `201640850d0edb7cfe318163cac71c26537d3988`. Les 10 jobs sont terminés avec succès sur Ubuntu 24.04 et Windows Server 2022.

- **SQLite GDExtension (moteur embarqué)** : le contrôleur commun rapporte six invariants PASS sur les deux OS. Le test arrête réellement le processus Godot à un point synchronisé, puis vérifie la récupération et la lecture attendue. Les deux frontières « before » et « after » ont chacune passé 100 répétitions par OS, soit 200 interruptions par OS et 400 au total. Le marqueur de fin n'est émis qu'après la réussite de toutes les répétitions de la frontière.
- **Autres adaptateurs du pilote commun** : LMDB, redb et journal natif Godot ont réussi les six marqueurs communs sur Ubuntu et Windows. Les jobs de stockage SQLite Python ont aussi passé les smokes et marqueurs communs ; ils restent une preuve distincte, car ils n'emploient pas la même version embarquée que la GDExtension.
- **Comparabilité des interruptions dans ce run** : SQLite GDExtension a passé 100 répétitions à chaque frontière et sur chaque OS ; les pilotes LMDB, redb et journal natif ont respectivement exécuté 10, 1 et 1 répétition par frontière. Les six invariants sont communs, mais les volumes d’interruptions ne l’étaient pas encore ; ce run ne permet donc pas de comparer statistiquement les interruptions entre candidats. Il ne couvre ni les redémarrages système ni les pannes électriques.
- Les six invariants observés sont : persistance confirmée relue, annulation invisible, rejeu idempotent, doublon conflictuel refusé, saut de révision refusé et atomicité multi-événement. Les journaux des dix jobs ont été lus après leur terminaison ; aucun échec de job.

**Portée et réserves** : ce run renforce la preuve de tolérance aux arrêts de processus SQLite, mais ne simule ni redémarrage du système ni panne électrique. Le pilote reste limité aux six invariants ci-dessus : leur correspondance avec des identifiants de la matrice complète de 40 scénarios n'est pas encore établie, donc aucune couverture en pourcentage des 320 combinaisons prévues n'est revendiquée. Les smokes ne constituent pas une comparaison complète de performance ni une qualification de sélection. Le problème d'import à froid signalé plus haut demeure ouvert. Aucun changement au SaveManager, aucune fusion, aucun vainqueur technique nouveau.


## Run DEV02-SQLite isolated lab 26 — 3 décembre 2026

Référence : GitHub Actions run 47091141265 (run #110), PR #669, commit testé `dbf53daa4e6a7097139904b432cce55d523495d0`. Les 10 jobs ont terminé avec succès sur Ubuntu 24.04 et Windows Server 2022.

- **Pilote commun** : les six invariants (relecture après confirmation, annulation invisible, rejeu idempotent, doublon conflictuel refusé, saut de révision refusé, atomicité multi-événement) ont réussi pour SQLite GDExtension, LMDB, redb et journal natif Godot sur les deux OS.
- **Interruptions de processus** : chaque pilote a passé 100 répétitions avant confirmation et 100 après confirmation, par OS. Cela représente 200 récupérations vérifiées par couple candidat/OS et 1 600 au total (4 pilotes × 2 OS × 2 frontières × 100). Le run 110 utilise une seule série LMDB par job ; les résultats de la campagne précédente ayant doublé LMDB sont conservés comme historique, mais ne servent pas à cette comparaison.
- **Journal natif Godot** : en plus des interruptions, les deux OS ont passé sept fixtures de troncature de fin, un contrôle positif avec trame complète et le refus d'une trame confirmée altérée par checksum.
- **Import Godot avec SQLite GDExtension** : le cold import échoue encore sur Linux (code `-6`) et Windows (code `3221225477`), avec le marqueur `GODOT_IMMEDIATE_IMPORT_UNRESOLVED`. L'import préenregistré passe sur les deux OS, puis l'import éditeur et le smoke runtime terminent avec le code 0. La cause du crash à froid n'est pas établie.
- Les jobs SQLite Python séparés ont passé leurs fixtures d'ancrage et de migration de modèle, ainsi que 10 répétitions par frontière. Ils utilisent SQLite 3.45.1 sous Ubuntu et 3.49.1 sous Windows, donc ne sont pas assimilés au moteur 3.51.3 de la GDExtension.

**Portée et réserves** : cette campagne valide les six invariants du pilote commun et les interruptions de processus répétées ; elle ne qualifie pas encore les 40 scénarios du contrat, la panne électrique réelle, le redémarrage du système, les performances comparables ou la migration réelle d'une sauvegarde. Les résultats ne modifient pas la sélection architecturale déjà approuvée. Aucun changement au SaveManager, aucune fusion. La PR #669 reste ouverte et en brouillon. Prochaine priorité : étendre les tests communs aux scénarios encore non exécutés du contrat, avec résultats normalisés par candidat, OS, version et commit.


## Run DEV02-SQLite isolated lab 30 — 3 décembre 2026

Référence : GitHub Actions run `47097699239` (run 114), PR #669, tête de PR `c80dbba81526d08aa3797e61e71098436ed75387`. Les 10 jobs ont terminé avec succès sur Ubuntu 24.04 et Windows Server 2022.

- **Scénarios communs** : les six invariants communs précédemment définis réussissent encore pour SQLite GDExtension, LMDB, redb et journal natif Godot sur les deux OS. Le nouveau marqueur `BENCH_COMMON_BACKUP_RESTORE PASS` est présent dans chacun des huit jobs candidats.
- **Instantané/restauration** : chaque stockage a été fermé avant copie. Le scénario modifie ensuite la source et restaure l’instantané dans un emplacement distinct ; la relecture retrouve l’état exact antérieur à la mutation. Pour SQLite GDExtension, le contrôle vérifie aussi l’intégrité et l’absence des fichiers WAL/SHM après fermeture.
- **Interruptions de processus** : les quatre candidats ont passé 100 répétitions avant confirmation et 100 après confirmation sur chacun des deux OS, avec récupération vérifiée à chaque répétition : 1 600 interruptions au total pour cette exécution.
- **Journal natif Godot** : les sept fixtures de troncature, le contrôle positif avec trame complète et le refus d’une trame confirmée altérée par checksum réussissent sur les deux OS.
- **SQLite GDExtension** : les smokes éditeur/runtime et SQL-01/02/03/04/06 passent sur Windows et Linux. L’import à froid échoue toujours (Linux code `-6`, Windows `3221225477`) ; l’import préenregistré réussit. La cause du crash reste inconnue.

**Portée et réserves** : le nouveau cas est un instantané cohérent d’un stockage fermé. Il ne teste pas une sauvegarde à chaud, une panne électrique, un redémarrage système, ni la durée de vie sur matériel réel. Le pilote commun documenté passe de 5 à 6 scénarios sur les 40 prévus : 48/320 cellules candidat × OS (15 %), sans prétendre couvrir les scénarios métier, migration et performance encore ouverts. Les interruptions de processus restent une mesure distincte de ces 40 scénarios. Aucun candidat n’est définitivement sélectionné par ces seuls résultats ; aucun changement au SaveManager et aucune fusion. La PR #669 reste ouverte et en brouillon. Prochaine priorité : poursuivre l’extension du contrôleur commun aux scénarios contractuels manquants, avec mesure de performance comparable séparée.


## Run DEV02-SQLite isolated lab 31 — 3 décembre 2026

Référence : GitHub Actions run `47113460557` (run 117), PR #669, commit testé `f3cf074ae081bb0bffe3c724eabdd669c0167d39`. Les 10 jobs ont réussi sur Ubuntu 24.04 et Windows Server 2022.

- **Historique de 10 000 événements** : pour chacun des quatre candidats, le test écrit dix lots de 1 000 événements synthétiques, ferme puis rouvre le stockage et compare les 10 000 événements exacts dans leur ordre attendu. Le marqueur `BENCH_COMMON_HISTORY_10000 PASS count=10000` et le contrôleur commun réussissent sur les huit couples candidat/OS.
- **Autres contrôles** : les jobs candidat conservent les six invariants communs, l’instantané/restauration à stockage fermé et les interruptions répétées. SQLite GDExtension passe aussi 100 interruptions avant et 100 après confirmation sur les deux OS.
- **Portée** : ce scénario vérifie la croissance et la récupération exacte à 10 000 événements dans le modèle synthétique. Il ne constitue pas une mesure de performance, une campagne prolongée, une migration réelle ni une simulation de panne physique. Les mesures comparatives de vitesse et les scénarios contractuels restants sont toujours à exécuter.

Selon le décompte du pilote commun déjà consigné, l’ajout porte la couverture à 7 scénarios sur 40, soit 56/320 cellules candidat × OS (17,5 %). Aucun changement du SaveManager et aucune fusion. La PR #669 reste ouverte et en brouillon. Prochaine priorité : poursuivre les scénarios communs manquants, puis établir les mesures de performance sous paramètres de durabilité comparables.



## Run DEV02-SQLite isolated lab 32 — 3 décembre 2026

Référence : GitHub Actions run `47126512863` (run 121), PR #669, commit testé `4352cff937caf900978c5b377528bad5b9721d24`. Les 10 jobs ont terminé avec succès sur Ubuntu 24.04 et Windows Server 2022.

- **Balayage d'historique** : aux seuils 1 000, 10 000 et 100 000 événements, chacun des quatre candidats a écrit des lots de 1 000, fermé puis rouvert son stockage et comparé exactement tout le préfixe persistant. Les trois marqueurs passent dans les huit couples candidat/OS. Le contrôleur commun a validé chaque sortie.
- **Pilotes** : SQLite GDExtension, LMDB 3.0.0, redb 4.3.0 et journal Godot natif passent ce balayage sous Windows et Linux. Les contrôles existants et les étapes d'interruption déjà présents dans le workflow sont restés verts. Les jobs SQLite Python séparés passent aussi les trois seuils, avec des versions SQLite différentes de l'extension embarquée.
- **Interprétation** : les tailles 1 000 / 10 000 / 100 000 étaient déjà ratifiées comme volumes d'historique. Ce balayage complète la vérification d'échelle du scénario d'historique ; il n'ajoute pas trois scénarios distincts au décompte et ne donne aucun résultat de vitesse ou de débit.

**Portée et réserves** : le pilote commun reste à 7 scénarios sur 40, soit 56/320 cellules candidat × OS (17,5 %). T05 registre corrompu, T06 double application persistante, T15 interruption réelle Windows et T16 canonicalisation restent à traiter selon le contrat ; la panne matérielle n'est pas simulée. La sélection des technologies n'est pas réouverte et aucun candidat n'est désigné par ce test. Aucun changement au SaveManager, aucune fusion. La PR #669 reste ouverte et en brouillon. Prochaine priorité : ajouter un rejeu identique après récupération/réouverture, puis reprendre les contrôles contractuels restants avant d'établir le jeu de mesures comparables de performance.



## Run DEV02-SQLite isolated lab 33 — 3 décembre 2026

Référence : run 128, GitHub Actions `47131502225`, PR #669, commit testé `f7426ae91974fa2a46c55df13fc281a4f0ec31e8`. Les 10 jobs ont terminé avec succès.

- **T06 — double application après récupération** : les quatre candidats ont fermé puis rouvert leur stockage, rejoué le même identifiant et vérifié que la révision et l’état récupéré restent inchangés. Le marqueur `BENCH_COMMON_PERSISTED_REPLAY PASS` apparaît dans les huit couples candidat/OS. Pour le runner Godot-SQLite, les valeurs exactes de la ligne rechargée sont comparées après rejeu.
- **Échelle d’historique** : les marqueurs 1 000, 10 000 et 100 000 événements restent présents dans les huit couples candidat/OS et les deux jobs SQLite Python.
- **Correction CI** : le run 126 (`47129579872`, commit `5d35bd3c441b2705947987668c3c54b5c55c5189`) a échoué parce que le runner Godot-SQLite ne produisait pas le nouveau marqueur commun, bien qu’il effectuât déjà un rejeu après réouverture. Le script a été complété par une comparaison exacte des champs relus ; le run 128 valide ce chemin sur Windows et Linux.
- **Couverture** : le T06 exécuté s’ajoute aux 7 scénarios déjà documentés : 8/40, soit 64/320 cellules candidat × OS (20 %). Ce décompte concerne les cas explicitement mappés, pas les répétitions d’interruption ni les trois tailles d’historique.

**Portée et réserves** : T05 registre corrompu, T15 interruption réelle Windows et T16 canonicalisation restent ouverts ; les autres scénarios T01–04 et T07–14 ne sont pas intégralement exécutés. La panne physique n’est pas simulée. Aucune mesure de performance comparable n’a été produite et aucun candidat n’est sélectionné. Aucun changement au SaveManager, aucune fusion. La PR #669 reste ouverte et en brouillon. Prochaine priorité : qualifier le contrôle T05 sur un modèle commun de registre puis poursuivre les autres cas contractuels ; mesurer les performances seulement après cette couverture.
