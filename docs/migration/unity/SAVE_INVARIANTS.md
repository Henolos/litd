# MIG-UNITY-01 — invariants de persistance
Lecture statique du 2 janvier 2027. Sources : archives #703 des PR #639/#669/#678/#685, matrice BOU-J sur main, DEV02_TRANSACTION_CONTRACT.md (proposition non validée). Aucun test nouveau exécuté. Les 40 règles G restent inchangées.

| ID | Assertions historiques | BOU-G | Recette cible et limites |
|---|---|---|---|
| SV01 | Canonicalisation indépendante de l'ordre des clés, ordre tableaux conservé, identité campagne/révision et mutation affectent hash, nombres finis, rejet entrées invalides | 05,20–24,34 | Définir format versionné C# et vecteurs interopérables ; SHA-256 historique ne fixe pas le choix ; politique champs imbriqués ouverte |
| SV02 | Aller-retour état imbriqué, blessures, équipement, modules opaques, copies entrée/sortie, isolation slots/QA | 14–16,20,25 | Tester projection réelle et isolation ; nombre slots et fichiers historiques non normatifs |
| SV03 | Secours valide préservé face à corruption, échec staging/rename/publication, retry | 03–04,29–32,34,38 | Ne jamais restaurer ancien état seul si confirmation supérieure ; fallback legacy historique non transposable tel quel |
| SV04 | Identité transaction, révision contiguë, pré/post état, doublon refusé, aperçu sans mutation | 05–08,17–19,35 | Même ID même contenu sans effet, contenu divergent refusé ; rejet doublon historique ne démontre pas idempotence intégrée |
| SV05 | Interruption avant/après commit, reprise répétable, journal tronqué/corrompu refusé, ancre absente/fausse et queue confirmée perdue refusées | 07–08,17,24,29–34 | Tester frontières SQLite réelles ; fichiers journal/ancre historiques ne prescrivent pas architecture cible |
| SV06 | Fixture décès, porte, clé, RNG et IDs préservés ; résolution explicite du suffixe ambigu | 09–13,18,30,36–37 | Tester conséquences gameplay réelles, succession, capture, crédits, RNG et effets différés ; aucune promotion de fixture |
| SV07 | Exclusion concurrente, libération après processus, protection cible étrangère, symlink et déplacement namespace | 06,20,31,39 | Tester écrivain unique, contention, arrêt et remplacement chemin sur Windows ; mécanisme de verrouillage non choisi, LOCK-01–07 restent ouverts |
| SV08 | SQLite interruption processus avant/après commit, integrity_check, rejet fichier invalide ; ANC-01–08 rollback, ancre, doublon, révision, corps altéré | 06–08,17–19,24,29–35,39 | Tester bibliothèque SQLite Unity effectivement retenue ; journal métier même base selon décision utilisateur ; paramètres journal/synchronous expérimentaux ; pas preuve coupure électrique |
| SV09 | Version manquante/incompatible refusée, migration opaque et source inchangée | 25–28,38 | Tester migrations réelles, identité et conséquences, échec sans destruction |
| SV10 | Audit préalable, propriétaire unique, porte de recette | 01–02,40 | Réutiliser DEV01, aucun SaveManager parallèle ; SAV-T01–16 et MC-007 à satisfaire |

## Sources précises
- tests/godot/test_save_canonical_headless.gd.txt, test_save_roundtrip_headless.gd.txt, test_save_transaction_preview_headless.gd.txt
- scripts/tests/save_recovery_regression_smoke_test.gd.txt
- tests/native/save_lock_lab/check.py.txt
- tools/experiments/sqlite_storage_lab.py.txt, sqlite_anchor_migration_lab.py.txt
- docs/qa/DEV02_TRANSACTION_CONTRACT.md
Tous chemins relatifs à historical/. Les assertions relues ne sont pas des résultats nouveaux.

## Limites et clôture
Les 40 identifiants G sont couverts par rapprochement documentaire, non par qualification. G09–13, G14–16, G20–23, G30, G32, G36–37 nécessitent notamment recettes métier réelles. G39 exige preuve Windows sur paquet cible, G40 interdit validation anticipée. Ne pas confondre intégrité SQLite, empreinte et validité fonctionnelle. Aucun choix de fournisseur C#, format, synchronisation, ancrage, compactage ou migration imposé. Préserver niveaux P/D et réserves historiques. Qualification Unity NOT_RUN. Recherche Internet avant prochain choix important.
