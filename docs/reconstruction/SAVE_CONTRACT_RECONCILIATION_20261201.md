# Réconciliation documentaire #639 / #669 — lot A

Statut : proposition de consolidation, aucune validation runtime. Sources figées : #639 383e833eb1e96c8982223d85805069b1b3f8ca3b ; #669 b8dd9a02c1ecfb917732ba2ff407f49927090a2a ; #667 80acf827fc9e325ce64c0b77f818999477739dc7 (BOU-G validé en conception, fusion non présumée). Les deux contrats historiques sont conservés sans modification ; leurs constats historiques ne sont pas des preuves actuelles.

## Réconciliation
- REC-01 : un seul SaveManager ; aucun raccordement ni modification avant sélection et validation DEV-02.
- REC-02 : architecture hybride active/secours protégé/registre ; identité campagne et transaction, révision de base et cible, version format et canonicalisation, mutations déterministes, résultats résolus, empreintes et preuve de confirmation. Les noms result_revision/target_revision et les formats physiques restent candidats. Publication uniquement après confirmation durable démontrée.
- REC-03 : EC03, or transporté et ressources du sac commun restent au lieu de défaite, soumis à possession, pillage, persistance et récupération ; aucun transfert implicite au coffre.
- REC-04 : cohérence atomique position, carte, temps, quêtes, exploration et conséquences ; génération au départ de la Guilde selon règles validées, pas de régénération implicite à la reprise.
- REC-05 : compagnie initiale Mara, Wei, Sami et personnage créé par le joueur (#671/#674). L'ancienne mention de roster indéfini est historique ; aucun schéma d'instance inventé.
- REC-06 : si frontière confirmée inconnue, chaîne lacunaire, divergence ou invariant violé, refuser la reprise automatique sans écraser les sources ; diagnostic explicite. Secours ancien seul interdit si révision supérieure confirmée.
- REC-07 : sauvegardes 0.31 et clés inconnues préservées ; migrations explicites sur copies, contrôle avant publication, source conservée en cas d'échec.
- REC-08 : 16 familles G-T01–16 et 40 scénarios DEV-02-BENCH distincts ; correspondances ci-dessous proposées, aucune preuve nouvelle. Les tests de laboratoire ne certifient pas le gameplay ni la durabilité physique.

## Traçabilité individuelle
Txx désigne G-Txx. Toutes les lignes restent non validées en runtime par ce lot.

| Règle et exigence | Référence de traitement | Contrôle proposé |
| --- | --- | --- |
| BOU-G01 : Auditer le gestionnaire de sauvegarde existant avant toute modification. | DEV-01 audit | audit |
| BOU-G02 : Ne créer aucun gestionnaire de sauvegarde parallèle. | REC-01 | audit |
| BOU-G03 : Respecter l'architecture hybride validée dans V8.3. | V8.3 / REC-02 | T04,T05 |
| BOU-G04 : Maintenir une sauvegarde active, un secours protégé et un registre transactionnel. | REC-02 / REC-06 | T04,T05 |
| BOU-G05 : Identifier chaque campagne, transaction et révision de manière non ambiguë. | REC-02 | T06,T16 |
| BOU-G06 : Enregistrer les modifications d'état dans des transactions cohérentes. | REC-02 | T01–03 |
| BOU-G07 : Une transaction incomplète ne peut être présentée comme confirmée. | REC-02 | T01–02 |
| BOU-G08 : La confirmation durable précède les actions dépendant d'une conséquence irréversible. | REC-02 | T03,T15 |
| BOU-G09 : Les morts définitives font l'objet d'une journalisation durable prioritaire. | V0 invariants | T03,T07,T15 |
| BOU-G10 : Les transitions de succession font l'objet d'une journalisation durable prioritaire. | V0 succession | T03,T08,T15 |
| BOU-G11 : Les crédits et récompenses confirmés ne sont attribués qu'une seule fois. | V0 récompenses | T06 + scénario crédit/récompense unique |
| BOU-G12 : Les résultats aléatoires déjà confirmés sont conservés. | V0 RNG | T09 |
| BOU-G13 : Les effets différés conservent leurs données de résolution et leur causalité. | V0 effets différés | T09,T16 + scénario causalité et échéance |
| BOU-G14 : Les objets, équipements et ressources conservent leur possession réelle. | REC-03 | T10 |
| BOU-G15 : Les déplacements, transitions de carte et modifications temporelles restent cohérents. | REC-04 | T13 |
| BOU-G16 : La sauvegarde couvre les états persistants de l'ensemble de la boucle jouable. | REC-04 / REC-05 | T07–13,T16 + inventaire exhaustif producteurs/consommateurs |
| BOU-G17 : La reconstruction applique les transactions confirmées dans leur ordre valide. | V0 reprise | T05,T06 |
| BOU-G18 : La reconstruction ne rejoue pas les actions déjà résolues. | V0 reprise | T09 |
| BOU-G19 : La réapplication d'une transaction confirmée est idempotente. | V0 idempotence | T06 |
| BOU-G20 : Les invariants fonctionnels sont contrôlés avant autorisation de reprise. | DEV-02 G20–24 | T16 |
| BOU-G21 : Une empreinte canonique permet de comparer les états persistants équivalents. | Contrat état § projection | T16 |
| BOU-G22 : La représentation canonique est déterministe et versionnée. | Contrat état § projection | T16 |
| BOU-G23 : Les empreintes d'intégrité ne remplacent pas les contrôles fonctionnels. | DEV-02 G20–24 | T16 |
| BOU-G24 : Une divergence non expliquée interdit la validation automatique de l'état restauré. | REC-06 | T14,T16 |
| BOU-G25 : Chaque sauvegarde identifie sa version de format. | REC-07 | T11 |
| BOU-G26 : Les migrations sont explicites, contrôlées et testées. | REC-07 | T11–12 |
| BOU-G27 : Une migration préserve les conséquences permanentes et les identités. | REC-07 | T11 |
| BOU-G28 : Une migration échouée ne détruit pas la source de récupération. | REC-07 | T12 |
| BOU-G29 : Le secours technique ne constitue pas un mécanisme de retour arrière libre. | REC-06 | T04,T14 + scénario secours ancien |
| BOU-G30 : Une restauration ne peut annuler une conséquence irréversible confirmée. | REC-06 | T07,T14 |
| BOU-G31 : Une récupération non démontrable entraîne un refus sécurisé. | REC-06 | T14 |
| BOU-G32 : Les erreurs de sauvegarde et de récupération sont signalées sans masquer leur gravité. | REC-06 | T14 + contrôle diagnostic explicite |
| BOU-G33 : Tester les interruptions aux différentes frontières transactionnelles. | REC-08 | T01–03,T15 |
| BOU-G34 : Tester les écritures incomplètes, les corruptions et les incohérences de révision. | REC-08 | T02,T04–05,T16 |
| BOU-G35 : Tester les tentatives de réapplication et de duplication des transactions. | REC-08 | T06 |
| BOU-G36 : Tester la conservation des morts, captures, récompenses et successions. | REC-08 | T07–08,T10 + scénarios capture et récompense unique |
| BOU-G37 : Tester la reprise des combats sans nouveau tirage des résultats confirmés. | REC-08 | T09 |
| BOU-G38 : Tester les migrations et la récupération depuis le secours technique. | REC-08 | T04,T11–12,T14 |
| BOU-G39 : Vérifier les garanties réelles de persistance sur la plateforme Windows ciblée. | REC-08 | T15 |
| BOU-G40 : Interdire la validation technique du système tant que les critères critiques de recette ne sont pas satisfaits. | REC-08 | T01–16 + porte de recette MC-007 |

## Limites de couverture
Les correspondances sont des pistes de test, non des preuves de couverture exhaustive. Les scénarios complémentaires explicités dans la matrice doivent être spécifiés et exécutés dans DEV-02 ; aucune famille G-T n'est renommée ni considérée validée.

## Réserves
Schéma canonique expérimental, sérialisation, algorithme, encodage, granularité, ancrage, compactage, fréquence des checkpoints, synchronisation Windows, performances et migration restent ouverts. MC-007 maintenue. Aucun changement de code, dépendance, sauvegarde ou workflow. Le schéma et ses tests sont reportés à un lot séparé pour éviter une référence active sans validation.
