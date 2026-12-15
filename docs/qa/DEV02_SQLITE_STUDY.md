# DEV-02 — Étude et expérimentations SQLite, 29 novembre 2026
Validation utilisateur : « Je valide SQLite comme candidat technique prioritaire, sans autoriser son intégration définitive. Enregistre l'étude et les neuf propositions dans la PR #669, termine l'inventaire par une méthode groupée, puis réalise les expérimentations EXP-01 à EXP-10 dans un environnement isolé conformément à V2.3. »
Comparatif : Godot JSON exige protocole maison ; SQLite fournit transactions ACID sous hypothèses de stockage ; Windows natif exige synchronisation et protocole spécifiques. SaveManager unique, aucun ajout moteur.
Sources : https://docs.godotengine.org/en/stable/classes/class_fileaccess.html ; https://sqlite.org/wal.html ; https://sqlite.org/pragma.html#pragma_synchronous ; https://sqlite.org/backup.html ; https://www.rfc-editor.org/rfc/rfc8785 ; https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-flushfilebuffers ; https://github.com/2shady4u/godot-sqlite/releases ; https://sqlite.org/releaselog/3_51_3.html.
## Neuf propositions non arbitrées
P01 SQLite + JSON canonique versionné ; P02 SHA-256 et chaîne ; P03 action logique complète ; P04 comparer WAL FULL et DELETE EXTRA ; P05 ancrage redondant, protocole ambigu = refus, restauration de tous fichiers hors modèle sans ancrage externe ; P06 checkpoints événements ou 100 transactions hypothèse ; P07 conserver registre intégral initialement ; P08 médiane 10ms p95 50ms p99 100ms, chargement 2s récupération 5s objectifs ; P09 migration explicite non destructive 0.31.
## Inventaire groupé
GET arbre récursif au socle 6091316ac9938d4aba23d88c7c99e2b79f539b15 : 2103 entrées, truncated=false, 107/107 chemins présents (92 bestiaire, 8 héros, 7 Guilde), aucun fichier référencé de taille <200 octets. SHA-256 binaires non recalculés. Deux chemins SQLite document/outillage, aucune extension identifiée par nom.
## EXP
EXP01 documentaire partiel : Godot-SQLite 4.9 cible Godot 4.7.1 et embarque SQLite 3.51.0, affecté par WAL-reset ; correctif 3.51.3 ou backports. Interdiction conservatoire d'intégration. Licence/dépendances transitives à finaliser.
EXP02 bloqué : Godot et Windows absents du laboratoire.
EXP03/04/08 partiels : Python sqlite3 3.46.1 Linux 6.18.57 x86_64, dossiers temporaires, une connexion active, 10 répétitions avant et 10 après commit par mode, processus os._exit(17), nouvelle connexion vérifie nombre de lignes et integrity_check ; 20/20 WAL FULL, 20/20 DELETE EXTRA. 300 commits par mode, payload texte 4096 octets : WAL médiane .413ms p95 .651 p99 .819 ; DELETE 1.586/3.531/5.563. Pas de panne électrique ni concurrence, version non éligible à recette.
EXP05 partiel : fichier arbitraire corrompu rejeté ; registre tronqué non testé.
EXP06 non exécuté : ancrage et preuve de frontière à concevoir.
EXP07 partiel : JSON Python sort_keys, séparateurs compacts, allow_nan=False, SHA256 ; permutation clés équivalente, permutation tableau distincte ; pas conformité RFC 8785.
EXP09 non exécuté : import 0.31 à concevoir.
EXP10 partiel : preuves ci-dessus, baseline 911ad6d 8/8 workflows déjà observés ; pas IV&V ni recette. Aucun changement SaveManager, originaux, fusion ou installation extension. Les mesures locales ne sont pas une preuve Windows.
