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
