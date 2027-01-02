# MIG-UNITY-01 — transfert technique, 31 décembre 2026

Archives historiques exactes, non exécutables comme qualification Unity. Les liens relatifs internes aux archives peuvent nécessiter la consultation de la branche source. Aucun code runtime ni choix technologique nouveau.

| Source | Fichiers archivés | Révision source |
|---|---|---|
| #685 | DEV02_TRANSACTION_CONTRACT.md, DEV02_SQLITE_STUDY.md, DEV02_BENCH_V1.md | 56810bc12bc24430cb8b059c2f5a4d23f05d4ae4 |
| #678 | save_canonical_envelope_v1.schema.json | fd9f52d7d2795dd42c9fd393f0718072dc716959 |
| #672 | COMBAT_A_PROTOTYPE_MANIFEST.json | b54df9079ce6f9030e49568b2f2fa40f81287835 |
| #616 | COMBAT_A_PROTOTYPE_20261112.md | 6989c08621c7b40cb23f88ad23125cd0c7d0cbe0 |

Six copies vérifiées par égalité SHA Git. Les contrats SAVE_PERSISTENT_STATE_CONTRACT_DRAFT.md et SAVE_IRREVERSIBLE_TRANSACTION_CONTRACT_V0.md existent déjà dans docs/reconstruction sur main ; comparer leurs versions historiques avant de conclure à leur réconciliation. #669, #639, #690, #692 et autres fichiers techniques restent à examiner. Aucune clôture de PR source. Requalifier sous Unity les invariants, SQLite et les recettes de combat. Rechercher sur Internet avant les prochains choix importants. Les réserves BOU et les validations humaines restent ouvertes.

## Complément de conservation
Six archives supplémentaires exactes (suffixe .txt pour éviter exécution) : rapport Hollowbrook #692 (0170dc676715eb626990baea614c6d654bbdd70d), deux scripts rig #690 (6444de2e149ebd7287f3238fa28be21d1a24d12d), deux rapports verrouillage #678 (fd9f52d7d2795dd42c9fd393f0718072dc716959), test combat #672 (b54df9079ce6f9030e49568b2f2fa40f81287835). Les deux contrats déjà présents sont identiques par SHA à la révision #639 a71a82eac529ac7096d31179e8286d3e2cdd5a44 (pas de duplication). Transfert partiel : contrôleurs SQLite et autres tests à comparer. Aucun essai Unity.

## Contrôleurs et tests complémentaires
Six sources Python SQLite de #685 (bench_common_controller, bench_sqlite_adapter, bench_reference_oracle, bench_namespace_oracle, sqlite_anchor_migration_lab, sqlite_storage_lab) et sept sources de #678 (trois fichiers tests/python et campaign_lock.hpp, main.cpp, check.py, CMakeLists.txt) archivées sous historical avec suffixe .txt. Égalité SHA vérifiée pour les treize. Aucun test exécuté ; dépendances et portabilité à qualifier. Les branches originales restent conservées.

## Complément du 1 janvier 2027 — DEV01/DEV02
Trois rapports supplémentaires archivés sous `historical/docs/qa/` avec suffixe `.txt`, depuis #685 (`56810bc12bc24430cb8b059c2f5a4d23f05d4ae4`), identiques également à #669 (`d4f2b975bd4bbca32a4cf4351440f94843ca70c2`). Absents de main lors du contrôle.
- DEV01_SAVE_AUDIT.md : `a1fec28e68b4e51201bc31548114b76aef942107`
- DEV02_LOCK_CONVERGENCE_20261201.md : `cfbfc420c88f93ee5f2f33493fd0d54a7ca75a2c`
- DEV02_MAP_REFERENCE_HANDOFF.md : `87763befd7d2ca6594477cf9330220c8eeb53c03`
Égalité des trois SHA après copie vérifiée. Total historique : 28 fichiers. Aucune qualification Unity ni clôture source. Recherche Internet avant prochain choix important.

## 2 janvier 2027 — sauvegarde, lot complémentaire
Source #639 `383e833eb1e96c8982223d85805069b1b3f8ca3b`. Copies historiques `.txt` vérifiées par SHA :
- `tests/godot/test_save_canonical_headless.gd` : `343f2089d60efc7a26b7fd09f5821be795d360b8`
- `tests/godot/test_save_roundtrip_headless.gd` : `c5a6fbf2597e6ed5c394a3b7c33be8a37ac45a77`
- `tests/godot/test_save_transaction_preview_headless.gd` : `1c00f8acc24bfa8d2f7dcc3062c49023d35625d3`
- `scripts/tests/save_manager_replacement_failure_fixture.gd` : `1bc82a9241c7676241e00d1949314a2c0dcc97fb`
Aucune exécution Unity. Recherche Internet avant prochain choix important.

## 2 janvier 2027 — récupération et Combat A
Copies `.txt` vérifiées par égalité de blob Git :
- #639 `383e833eb1e96c8982223d85805069b1b3f8ca3b` : `scripts/tests/save_recovery_regression_smoke_test.gd` — `625156fae25736923c0d9a38f929378b9063704b`.
- #669 `d4f2b975bd4bbca32a4cf4351440f94843ca70c2` : `tests/godot/test_dev01_save_characterization.gd` — `7165f6b6323e7ba06c2966cbf8477a068be810f0`.
- #672 `b54df9079ce6f9030e49568b2f2fa40f81287835` : `scripts/prototype/combat_a.gd` — `a53456e9675ac3b9db86c6c512a434cb32909d9d` ; `scenes/prototype/combat_a.tscn` — `52bc4f07e7421b681fce734d27fbed2d99573839`.
36 archives historiques ; invariants à extraire et confronter aux règles BOU, aucune qualification Unity. Recherche Internet avant prochain choix important.


### MIG-UNITY-01 — consolidation du 2 janvier 2027
36 archives historiques recensées ; trois documents de transfert relus après écriture : `docs/migration/unity/COMBAT_A_INVARIANTS.md` (9 groupes), `docs/migration/unity/SAVE_INVARIANTS.md` (10 groupes, rapprochement G01–40), `docs/migration/unity/ART_RIG_INVARIANTS.md` (8 groupes). Lecture statique, aucune promotion des preuves historiques, aucune modification normative. Option 2D modulaire conservée ; qualification Unity NOT_RUN. Restent inventaire des sources non transférées, réconciliation avec main et PR concurrentes, CI et critères de clôture documentaire. Recherche Internet avant prochain choix important.


## Réconciliation historique — 2 janvier 2027
40 archives historiques : quatre sources comparatives #685 56810bc12bc24430cb8b059c2f5a4d23f05d4ae4 ajoutées et vérifiées par blob : bench_common_initial.py 70686d8b62a3eed3e346b03f9da4bb6c5fbe8a99 ; bench_lmdb_adapter.py 7805dda08881b3ea67544fc30a5e3e0d8405398a ; bench_redb/Cargo.toml e259fa43793734d7035d28de6c353807576c477e ; bench_redb/src/main.rs 24655555396e3622051dfb52f190c69e3a2200e3 (historical/tools/experiments/, suffixe .txt). SOURCE_INVENTORY.md : 37 chemins résiduels avant ces quatre copies. HISTORICAL_RECONCILIATION.md conserve les différences textuelles des maîtres #685/#690/#692 et bibliothèque #692 sans rétablir les formulations anciennes. Deux contrats #639 identiques sur main : 5d3c7675c609e377070e8ca74970b65cc1c1b037 et da58d06811bff86ae1641de2045437b6f03ca60b. Qualification Unity NOT_RUN ; variantes de sources et clôture des PR historiques restent à contrôler. Recherche Internet avant prochain choix important.


## Variantes DEV02 — 2 janvier 2027
Comparaison #669 d4f2b975bd4bbca32a4cf4351440f94843ca70c2 / #685 56810bc12bc24430cb8b059c2f5a4d23f05d4ae4. Dix chemins comparés, sept identiques, trois variantes #669 archivées sous historical/variants/pr669/tools/experiments/ : bench_common_controller.py.txt 4551b45ec1bf854373dcf76398a20207acc255da ; bench_common_initial.py.txt 5523cbf4911325c898861e7bf1f69bd2d12fe35d ; bench_redb/src/main.rs.txt 1ad9ea37444be67c855885cc8edab24255c3e1aa. Contrôle des cinq archives communes :
- bench_sqlite_adapter.py db281f1ffd87f18d01f1d284867dbf34e1346a27 identique
- bench_reference_oracle.py 0935c58d4800efacc0e8ce00c77ce1e57093c032 identique
- bench_namespace_oracle.py c0ba95f0fbe7745b54ebca27d45791b9b1c577b2 identique
- sqlite_storage_lab.py 2534ef16ee5ef808d27547b750696ada5ba96136 identique
- sqlite_anchor_migration_lab.py f2721d565c1db66f46b602fc3f79e9638e380dd5 identique
43 fichiers archivés recensés ; aucun test relancé ni qualification Unity. Recherche Internet avant prochain choix important.


## Comparaison LOCK #639 / #678 — 2 janvier 2027
Révisions 383e833eb1e96c8982223d85805069b1b3f8ca3b et fd9f52d7d2795dd42c9fd393f0718072dc716959 : 17 chemins communs, 14 blobs identiques, 3 divergents. Schéma, cœur natif, tests Python et intégration GDExtension hors check_godot identiques. pyproject.toml : 0de2ff505662cfcb200d7a6265d92827a5adca65 / 12d1eefab986a3046503fb5b1eb03e69e47c320a ; requirements-dev.txt : 93072039e58d6fd9ad8d8d92f3c7874919a7106f / 2a51cef7be25dce3b74f046f6c15a8cf253fc4e5 ; jsonschema plage versus pin 4.26.0. tests/native/save_lock_lab/check_godot.py : ce2f091b0619a88989fb71225252014e4fd003f0 / 24a9a237e9e93894ae6f6765a401fb70564b1797 ; #678 nettoie trois variables de diagnostic et impose un délai global monotone de 30 secondes. Références historiques par SHA, pas de portage automatique ; aucune nouvelle exécution. Clôture conditionnée à la conservation des branches et au transfert documentaire. Recherche Internet avant prochain choix important.


## Comparaison Combat A #616 / #672 — 2 janvier 2027
Sources 6989c08621c7b40cb23f88ad23125cd0c7d0cbe0 / b54df9079ce6f9030e49568b2f2fa40f81287835. Neuf chemins communs : trois identiques (manifest, scène, test contrat runner), six divergents (script combat, test headless, test domain selector, test reconstruction, runner shell, audit reconstruction). #672 remplace le roster ancien par la compagnie narrative Mara/Wei/Sami/joueur, ordre expérimental, contrôle de composition et nettoyage des ennemis au redémarrage. Script #616 a29e20e184c45c29a1d4237e1d3d1083f830865a / #672 a53456e9675ac3b9db86c6c512a434cb32909d9d ; test headless 5e7b4d38abb6f9b9b854d6b9c2dd9d99ffbab2f6 / 832334ee0652cfaf8be18206dd9cf5d1b8895fc9. Audit #672 étend les révisions autorisées avec preuves et les manifestes carte/guilde ; dépendant de Godot. Runner shell : différence de blob, sémantique non établie. Source unique #616 : COMBAT_A_PROTOTYPE_20261112.md déjà archivée ; #672 : .github/workflows/combat-a-playtest.yml référence historique. Conserver les branches originales, #672 référence expérimentale sous réserve des décisions ultérieures. Aucun test relancé, aucune qualification Unity. Recherche Internet avant prochain choix important.
