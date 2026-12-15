# DEV-01 — Audit et caractérisation (29 novembre 2026)
Socle moteur 6091316ac9938d4aba23d88c7c99e2b79f539b15 ; exigences BOU-G sur PR #667, 80acf827fc9e325ce64c0b77f818999477739dc7, non fusionnée. Aucun changement moteur ni originaux. MC-007 : assurance technique, pas IV&V.
## Matrice
Conserver DataLoader, services audio, profils, graines, tests de stockage, registre artistique. Adapter hub, Guilde, prototype à nœuds, générateur et SaveManager unique. Créer état commun et registre transactionnel dans le périmètre du SaveManager après audit. Écarter du gameplay final téléportation, combattants fictifs réinitialisés, planches intégrales, exploration 3D.
## Dépendances
Prototype : data/prototypes/litd1_node_map_loop.json. Guilde : data/guild_new_npcs.json, data/guild_bestiary_research.json, planches tavernier et médecin, scènes hub et bestiaire. Hub : bestiaire, prototype, Guilde, playtest_gallery. Générateur : dungeon_run_seed.gd, dungeon_profile.gd, data/dungeons/hybrid_generation_rules.json. Fixture de panne : hérite du SaveManager. Inventaire transitif et empreintes binaires non exhaustifs.
## BOU-G
G01,02,25,40 satisfaites au niveau inspecté (dont exigences procédurales). Partielles : 03,04,14,16,21,23,26,28,31,32,33,34,38. Contradictions : 29,30. Autres non démontrées. Aucun verdict de recette.
## Tests
T01 avant écriture ; T02 pendant écriture ; T03 après confirmation ; T04 corruption active ; T05 corruption registre ; T06 idempotence ; T07 mort ; T08 succession ; T09 tirages ; T10 possession ; T11 migration ; T12 échec migration ; T13 déplacement/temps ; T14 refus ; T15 Windows ; T16 empreinte canonique. Les tests de caractérisation ci-joints couvrent seulement T04/T07/T14 (rollback observé), T12 (version rejetée), et risque QA/format brut. Les autres nécessitent contrat transactionnel ou injection de panne ; non implémentés. Ne pas assimiler un défaut reproduit à une recette réussie.
## DEV-02
Reproduire, définir contrat et invariants, registre, stockage, récupération, migrations, isolation QA, recette automatisée, Windows, MC-007. Aucun gestionnaire parallèle. Paramètres ouverts : sérialisation, granularité, synchronisation, checkpoints, compactage, migration. Pas de fusion avant preuves et protections.

## Preuves expérimentales — première exécution
CI 46300592819, job 141464335414 : 8/8 étapes, DEV01_CHARACTERIZATION_COMPLETE failures=0 ; rollback T04/T07/T14, QA rollback, format brut et rejet version observés. Fixtures opaques, pas de véritable combat. Job 141464335681 : 1534 tests Python réussis, 1 échec cardinalité ; contrôle adapté sans suppression, nouvelle exécution nécessaire. Job 141464334996 : runtime, negative, roundtrip PASS. Avertissement libfontconfig et erreur de copie injectée observés. Extension T01/02/03/08/09/10/11/13/14 : stockage seulement, pas de panne processus ni sémantique transactionnelle. T05/06/15/16 restent non implémentés. Inventaire transitif non clos.
