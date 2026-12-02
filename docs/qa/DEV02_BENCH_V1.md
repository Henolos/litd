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
