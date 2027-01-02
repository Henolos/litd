> **Révision proposée : V8.3 complétée par l’addendum de réconciliation du 24 novembre 2026 ci-dessous. La source V8.3 du 23 novembre est archivée sans modification.**

# LITD 1 — Document maître V8.3 — clôture des 40 arbitrages

**Date : 23 novembre 2026.** **Statut : conception validée, non implémentée et non testée.** La V8.2 et son socle historique V8.1 sont conservés intégralement après cette section. Les règles récentes prévalent seulement sur les contradictions expressément tranchées. **Clôture : série des arbitrages n° 1 à 40 close en conception ; chantier d'implémentation non clos.**

## Registre des décisions complémentaires

| N° | Décision | Statut |
|---|---|---|
| 37 | Vérification des invariants métier et empreinte SHA-256 canonique de l'état persistant reconstruit. | 🟢 Validé en conception |
| 38 | Migrations versionnées et sécurisées ; original préservé ; conversion sur copie ; validation avant publication. | 🟢 Validé en conception |
| 39 | Mode de récupération sécurisé et guidé ; aucune reconstruction inventée ni modification des originaux ; restauration uniquement d'états démontrablement cohérents. | 🟢 Validé en conception |
| 40 | Validation progressive : tests automatisés, interruptions simulées, migrations et essais réels sur Windows avant validation technique. | 🟢 Validé en conception |

## Règles techniques consolidées des arbitrages 30 à 40

1. **Unité atomique :** une action entièrement résolue avec toutes ses conséquences interdépendantes (dégâts multi-cibles, morts, captures, effets, ressources et crédits). Une succession peut constituer une transaction séparée si un état durable `succession_pending` garantit son achèvement exactement une fois.
2. **Journal durable :** une transaction irréversible confirmée doit inclure son identité de campagne, son ordre, sa révision de départ, ses préconditions, les modifications d'état nécessaires à une reprise complète, les événements permanents, l'état aléatoire nécessaire, les identifiants de crédits et une preuve d'intégrité. Ne jamais appliquer un marqueur de mort isolé à un état incompatible.
3. **Validation :** préparer, écrire, synchroniser durablement les données et la preuve de confirmation, puis publier l'instantané et le manifeste. La méthode exacte de synchronisation des fichiers et répertoires doit être adaptée à Windows et au système de fichiers. Une écriture non durable ne peut être garantie après coupure.
4. **Reconstruction :** partir du dernier instantané vérifiable, rejouer dans l'ordre uniquement les modifications d'état confirmées, sans resimuler les actions ; vérifier préconditions, unicité des transactions et continuité des révisions ; refuser les divergences.
5. **Invariants :** aucun héros unique dupliqué, aucune résurrection interdite, succession unique, pas de crédit personnel posthume, pas de double attribution, causalité et durée des effets conservées, ressources et équipement non dupliqués, acquis collectifs et quêtes persistants, ordre des transactions strict.
6. **Empreinte canonique :** représentation stable et documentée de l'état persistant (ordre des clés et collections, encodage, nombres, null, champs facultatifs, versions) ; exclure les données purement transitoires. Comparer SHA-256 attendu et calculé **en plus** des invariants. Une empreinte ne protège pas contre la modification volontaire du fichier et de son empreinte.
7. **Migrations :** versions distinctes du schéma de sauvegarde, des données de jeu et des règles ; chaîne explicite de migrations testées ; conversion non destructive sur copie ; conservation de l'original ; contrôle des invariants et empreintes avant publication ; version future inconnue non écrasée.
8. **Récupération guidée :** inspecter manifestes, instantanés et journaux ; ne proposer que des révisions entièrement vérifiables ; conserver les originaux ; ne jamais reconstruire artificiellement une mort, une succession ou un inventaire manquant ; si aucune reprise cohérente n'existe, bloquer la reprise de cette campagne avec diagnostic clair.
9. **Limites :** pas de garantie absolue contre la perte de données non synchronisées, panne matérielle, corruption de tous les supports ou copie manuelle d'anciennes sauvegardes hors ligne. Les garanties ne sont pas prouvées avant tests réels.

## Plan du chantier d'implémentation (proposé, non exécuté)

| Phase | Travaux | Preuve exigée |
|---|---|---|
| P0 — Audit | Examiner `Henolos/litd`, branche `main`, PR ouvertes, architecture de sauvegarde, scènes/scripts et environnement Windows ; ne pas créer de système parallèle | Inventaire des fichiers et écarts sourcé par commits |
| P1 — Contrat | Définir schémas de transaction, invariants, canonicalisation, versionnement et scénarios de référence | Spécifications revues + jeux de données de test |
| P2 — Prototype | Implémenter journal, instantanés, confirmation durable, restauration idempotente et secours sur branche isolée | Tests unitaires et d'intégration reproductibles |
| P3 — Résilience | Injecter des interruptions à chaque frontière ; corruptions, doublons, pertes de manifeste, attaques multi-cibles et succession | Matrice de tests automatisés, résultats et logs |
| P4 — Migration | Tester sauvegardes anciennes, futures et migrations interrompues ; garantir la conservation des originaux | Corpus de sauvegardes et rapports comparatifs |
| P5 — Windows | Produire un build identifiable ; vérifier fermeture forcée, reprise, sauvegardes sur disque réel et interface de récupération | Captures/logs, build et observations d'essai réels |
| P6 — Validation | Réconcilier les anomalies, contrôler les non-régressions, documenter limites et décider l'intégration | Rapport de validation, PR revue, décision explicite |

**Critères de passage :** zéro duplication/résurrection non autorisée ; aucune transaction partielle reconnue ; reprise identique à l'état persistant attendu ; corruption détectée sans modification des originaux ; migrations réversibles par préservation des sources ; essais Windows documentés. Aucun taux de réussite ni pourcentage de progression ne peut être annoncé sans résultats mesurés.

**État réel au 23/11/2026 :** décisions n° 1 à 40 closes en conception ; intégration documentaire réalisée dans cette V8.3 ; aucune implémentation ni campagne de tests attestée dans cette opération. **Avancement du chantier d'implémentation : À évaluer. Avancement du projet global : À évaluer.**

---

# Archive intégrale : V8.2 et socle V8.1

# LITD 1 — Document maître de conception V8.2 — consolidation des arbitrages 11 à 36

**Date : 23 novembre 2026**  
**Statut : décisions validées en conception ; intégration documentaire uniquement. Aucune implémentation ni validation en jeu attestée.**  
**Socle : V8.1 conservée intégralement ci-dessous.** Cette section nouvelle prévaut sur les passages historiques incompatibles pour les points expressément arbitrés. Les paramètres présentés comme indicatifs restent à équilibrer.

## Registre complémentaire des arbitrages validés

| N° | Décision validée en conception |
|---|---|
| 11 | Successeur : points de compétence correspondant au niveau hérité ; emplacements passifs personnels à regagner par maîtrise et défi. |
| 12 | Successeur : attributs de base de sa classe et points liés au niveau hérité à répartir dans les contraintes de classe. |
| 13 | Successeur : traits personnels initiaux compatibles, développement personnel sans héritage des traits du défunt. |
| 14 | Deux emplacements passifs de progression personnelle obtenus par accomplissements de classe/rôle, non par niveau numérique seul. |
| 15 | Deux jalons de maîtrise, fondamental et avancé ; contribution réelle en expédition obligatoire, entraînement de refuge complémentaire. |
| 16 | Objectifs de maîtrise mesurables et spécifiques à la classe/spécialisation, comptage automatique des contributions réelles. |
| 17 | Fondamental : 3 situations distinctes sur ≥2 expéditions et ≥2 catégories ; avancé : 6 situations supplémentaires sur ≥3 expéditions et ≥3 catégories, avec danger significatif ; pas de réutilisation. |
| 18 | Bonus d’entraînement évolutifs avec bâtiments, plafonnés ; ne remplacent pas diversité des expéditions et catégories. |
| 19 | Crédits et déblocages reconnus immédiatement en jeu, conservés après retraite/échec si le héros survit ; mort efface sa progression personnelle jouable. |
| 20 | Capture non létale réussie = victoire pour défi personnel si contribution active et héros vivant à résolution ; pas de coup final requis. |
| 21 | Progression par situations tactiques résolues, non par nombre brut d’actions. |
| 22 | Crédit individuel si contribution significative et vérifiable ; plusieurs héros peuvent être crédités pour une même situation. |
| 23 | Seuils hybrides selon rôle : 15 % des PV max de la cible indicatif pour soin/protection/dégâts OU conséquence tactique significative démontrable ; contrôle/capture par résultat effectif. |
| 24 | Pas de plafond arbitraire par combat ; seules menaces réellement distinctes comptent ; anti-farming. |
| 25 | Nouvelle menace reconnue par signature ou changement significatif du contexte tactique ; identifiant seul insuffisant. |
| 26 | Seuils de changement contextuel indicatifs (30 % PV alliés, 25 % dégâts potentiels entrants, 50 % ressource pertinente perdue) OU événement déterminant objectivable. |
| 27 | Traçabilité causale directe/indirecte/différée ; au plus un crédit par héros et situation ; sans plafond par combat. |
| 28 | Effets suivis durant leur activité et conséquences directement attribuables, sans limite arbitraire de tours ; corrélation seule insuffisante. |
| 29 | Aucun nouveau crédit personnel après mort définitive ; effets persistants possibles selon règles ; faits antérieurs archivables, non hérités. |
| 30 | Sauvegardes automatiques sécurisées en expédition ; attribution idempotente des crédits et états cohérents. |
| 31 | Reprise du combat au dernier état sécurisé à frontière cohérente ; événements déjà validés préservés. |
| 32 | Sauvegarde active + secours technique protégé ; registre cohérent des conséquences permanentes. |
| 33 | Registre transactionnel associé aux instantanés par révisions et validations cohérentes. |
| 34 | Journal durable prioritaire des morts définitives et transitions de succession, récupération transactionnelle cohérente. |
| 35 | Journal des conséquences permanentes et des données de résolution nécessaires à une reprise cohérente et déterministe. |
| 36 | Reconstruction par réapplication ordonnée des modifications d’état validées, sans resimulation des actions déjà résolues. |

## Spécification consolidée : maîtrise, succession et sauvegarde

### Succession et maîtrise individuelle
- Après l'anéantissement des quatre combattants, la succession narrative et la persistance du monde suivent les arbitrages 4 à 10 de V8.1.
- Le successeur reçoit le niveau numérique et les points de compétence correspondants, avec attributs et traits personnels propres à sa classe. Les emplacements passifs personnels doivent être regagnés ; les acquis collectifs restent acquis.
- La maîtrise se fonde sur des situations tactiques **résolues**, des contributions causales significatives, la diversité des expéditions et des objectifs, et des jalons distincts. Les seuils de 15 %, 30 %, 25 % et 50 % restent des **repères indicatifs**, pas des paramètres équilibrés par playtest.
- Une situation peut créditer plusieurs héros distincts, mais jamais plusieurs fois le même héros pour la même situation et le même jalon. Les contributions différées sont suivies sans limite arbitraire de tours, sous réserve d'une causalité démontrable.
- Une mort définitive interdit les nouveaux crédits personnels ; un effet déjà créé peut se poursuivre si les règles le permettent. Les accomplissements passés peuvent rester archivés sans être transmis au successeur.

### Architecture de sauvegarde validée
- Une sauvegarde active, un secours technique protégé et un registre transactionnel des conséquences permanentes sont associés par identifiants de campagne, transactions et révisions.
- Les conséquences irréversibles (morts définitives, transitions de succession) nécessitent une journalisation durable prioritaire, avant de permettre la poursuite des actions qui en dépendent.
- Les transactions enregistrent les modifications d'état et les données de résolution indispensables pour reconstruire un état cohérent, y compris lorsque les conséquences sont différées ou aléatoires.
- La reconstruction réapplique **dans l'ordre** les modifications d'état confirmées ; elle ne recalcule pas les attaques ni les tirages déjà résolus. La réapplication doit être idempotente.
- La confirmation d'une transaction doit désigner un ensemble cohérent ; une écriture incomplète ne peut pas être présentée comme validée. Une coupure antérieure à toute écriture durable peut faire perdre l'événement encore uniquement en mémoire vive.
- Une sauvegarde de secours n'autorise pas un retour arrière libre annulant des conséquences irréversibles confirmées. Si une reconstruction cohérente ne peut pas être prouvée, le jeu doit refuser la restauration plutôt qu'inventer des données.

### Invariants de reconstruction proposés, non encore arbitrés séparément
1. Identité unique des héros et absence de résurrection d'un héros définitivement mort.
2. Successeur unique par transition de succession confirmée.
3. Crédits de maîtrise attribués une seule fois par héros, situation et jalon ; pas de crédits posthumes.
4. Conservation de la causalité, des auteurs et des durées des effets différés.
5. Cohérence des inventaires, ressources, formations, captures, blessures et équipements.
6. Persistance des connaissances collectives, quêtes générales, bâtiments et conséquences narratives.
7. Application des seules transactions confirmées, dans l'ordre, une seule fois.

### Points encore ouverts, à ne pas considérer comme validés
- Arbitrage 37 : validation par invariants et empreinte canonique de l'état persistant (option B recommandée, non validée à ce stade).
- Arbitrages 38 à 40 : sérialisation/versionnement, migrations/récupération, et critères de recette/gel du périmètre (ordre de travail proposé, non validé).
- Granularité précise des checkpoints ordinaires, détails des transactions, garanties de synchronisation propres aux plateformes et comportement UX en cas de corruption.
- Les autres questions de gameplay et de production signalées dans V8.1 restent ouvertes lorsqu'elles ne sont pas explicitement résolues par les arbitrages 11 à 36.

### Statut d'exécution
- **Réalisé :** consolidation documentaire des arbitrages 11 à 36 sur socle V8.1.
- **Non réalisé :** audit du code de sauvegarde dans GitHub, implémentation, exécution des tests, vérification des performances, validation sur build jouable.
- **Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.**

---

# Socle V8.1 conservé intégralement (archive et références antérieures)

# LITD 1 — Document maître V8.1 : arbitrages de succession et persistance

**Statut : validé en conception, non implémenté ni testé.** Cette section est prioritaire sur les passages historiques contradictoires de la V8.0, conservée intégralement en annexe. Aucun point non tranché ne doit être considéré comme validé.

## Registre des décisions

| N° | Décision | Statut |
|---|---|---|
| 1 | Exploration par grande carte à nœuds ramifiés, retours et chemins cachés ; remplace la 3D isométrique. Combats 2D conservés. | Validé |
| 2 | Bestiaire persistant et maîtrise individuelle des compagnons ; précisé par le n° 5. | Validé |
| 3 | Même protagoniste survivant après Game Over. | **Remplacé par n° 4** |
| 4 | Après anéantissement des quatre combattants, nouveau protagoniste et nouvelle compagnie. Monde, narration, quêtes principales et secondaires générales conservent leur progression. Épreuves de Guilde avant reprise des missions. | Validé |
| 5 | Bestiaire transmis par les archives consultables de la Guilde ; maîtrise individuelle du successeur à reconstruire. | Validé |
| 6 | Réservistes survivants, progression intacte et disponibilité immédiate selon leur état normal. | Validé |
| 7 | Nouveau protagoniste au niveau numérique du précédent ; classe, identité, maîtrise et choix personnels nouveaux. Points de compétence à répartir. | Validé |
| 8 | Réputation et acquis relationnels permanents conservés ; liens personnels du successeur à construire ; souvenirs et relations des survivants préservés. | Validé |
| 9 | Quêtes personnelles d'un héros unique mort définitivement interrompues ou inaccessibles ; quêtes déjà terminées et acquis conservés. | Validé |
| 10 | Quêtes principales et quêtes personnelles/secondaires propres aux héros uniques sans dépendances de progression réciproques. | Validé |

## Règles actives après Game Over

1. **Mort définitive.** L'anéantissement des quatre combattants actifs entraîne la mort du protagoniste et des trois compagnons engagés, même si des réservistes survivent. Aucun héros unique mort ne revient ni ne peut être recruté de nouveau.
2. **Succession narrative.** Un nouveau protagoniste prend la relève, sans remise à zéro du monde, des choix, des conséquences, ni de l'état des quêtes principales et secondaires générales. Les épreuves spécifiques de la Guilde constituent une condition temporaire d'autorisation de reprise, **pas** une réinitialisation des quêtes. Le maître de la Guilde peut relever une ressemblance avec un héros disparu ; sa signification n'est pas fixée.
3. **Niveau du successeur.** Le niveau numérique du précédent protagoniste est transmis, pas sa classe, son identité, sa maîtrise pratique ni ses choix de spécialisation. Les points de compétence du nouveau personnage sont à répartir selon sa classe. Le calcul exact des points, des attributs, des traits et des emplacements passifs reste à arbitrer.
4. **Réservistes.** Les héros demeurés à la Guilde survivent et restent immédiatement disponibles, sous réserve des restrictions ordinaires liées à leur état. Ils conservent leurs niveaux, compétences, traits, équipements, blessures, souvenirs, affinités et maîtrise individuelle. Les héros morts ne sont pas replacés en réserve.
5. **Bestiaire.** Toutes les découvertes acquises restent accessibles dans les archives de la Guilde. Le successeur développe sa maîtrise propre ; les survivants gardent la leur.
6. **Hub et biens.** Bâtiments et améliorations du hub, coffre et biens/or qui y ont été déposés persistent, conformément aux règles V8.0. L'équipement porté par les combattants anéantis n'est pas transféré magiquement au coffre ; la récupération éventuelle dans le monde obéira aux règles des corps et du butin encore à préciser.
7. **Réputation et relations.** Réputation de la compagnie et conséquences collectives conservées. Les PNJ et compagnons se souviennent de leurs liens avec le héros mort, mais le nouveau protagoniste ne reçoit pas automatiquement ses affinités personnelles. Les survivants gardent leurs relations. Les déblocages permanents issus des relations (lieux, services, accès, récompenses déjà obtenues) restent acquis, sans faire revenir un personnage mort.
8. **Héros uniques.** Un héros unique vivant, déjà recruté et présent à la Guilde reste recruté et disponible. Un héros unique mort ne peut être recruté une seconde fois. Les héros uniques ne sont jamais dupliqués par le renouvellement du tableau de recrutement.

## Indépendance des quêtes et exception des héros uniques

- **Quêtes principales :** elles ne dépendent jamais de l'accomplissement d'une quête personnelle d'un héros unique. Aucun objet, personnage, accès ou événement exclusivement fourni par une telle quête ne peut bloquer la progression principale.
- **Quêtes personnelles/secondaires propres aux héros uniques :** elles ne dépendent pas réciproquement de la progression de la quête principale. Elles peuvent refléter le contexte du monde sans dépendance bloquante.
- **Si le héros unique meurt :** ses quêtes personnelles non commencées deviennent définitivement inaccessibles, celles en cours sont définitivement interrompues, celles achevées restent achevées. Les conséquences et déblocages permanents déjà obtenus restent acquis ; les récompenses jamais obtenues ne sont pas attribuées rétroactivement.
- **Quêtes secondaires générales :** leur état persiste après succession. Le sort de ces quêtes si un PNJ non héroïque indispensable meurt demeure une question ouverte.

## Contradictions historiques explicitement résolues

- La survie du même protagoniste après Game Over est **obsolète** : le nouveau protagoniste succède au défunt.
- Le bestiaire exclusivement personnel sans transmission est **obsolète** : archives persistantes de la Guilde, maîtrise individuelle non héritée.
- Toute remise à zéro des quêtes principales ou secondaires générales après Game Over est **obsolète**.
- La poursuite des quêtes personnelles d'un héros unique mort est **interdite**.
- Les dépendances de progression entre quêtes principales et quêtes personnelles des héros uniques sont **interdites**.
- L'exploration 3D isométrique comme système actif est **remplacée** par la carte à nœuds.

## Points ouverts et contrôles nécessaires

- Calcul exact des points de compétence, attributs, traits et passifs du successeur au niveau hérité.
- Contenu et conditions des épreuves de succession ; distinction entre accès temporairement verrouillé et progression des quêtes conservée.
- Règles de récupération des équipements et corps, notamment après Game Over.
- Réactions relationnelles détaillées, exceptions liées à la présence physique d'un héros mort, et destin des héros uniques jamais recrutés.
- Vérification des scénarios : aucune dépendance bloquante entre trame principale et quêtes personnelles des héros uniques.
- Équilibrage en prototype : successeur de niveau hérité, vétérans conservés, difficulté des épreuves.
- Le NG+ après victoire reste distinct de la succession après défaite.

**État d'exécution :** consolidation documentaire uniquement. Aucune implémentation, aucun test en jeu, aucune modification GitHub réalisés par cette mise à jour.

---

# Annexe historique : V8.0 intégrale, conservée pour traçabilité

# LITD 1 — DOCUMENT MAÎTRE DE CONCEPTION
**Version courante : 8.0 — document maître évolutif (conception) ; sections historiques conservées**  
**Date : 17 novembre 2026**  
**Périmètre : huit documents sources identifiés dans la conversation ; aucun dépôt ni jeu audité.**

## A. Règles de lecture et statut

- **Validé en conception** : décision explicitement confirmée, sans preuve de fonctionnement.
- **Préférence provisoire** : choix envisagé mais non arrêté définitivement.
- **Hypothèse / étude** : option proposée, non approuvée.
- **À arbitrer** : conflit, exception ou paramètre non résolu.
- **Non testé** : aucune preuve de fonctionnement en jeu dans les sources.
- Les arbitrages **explicites récents** de la fiche V2.1 et de la référence UI du 16 novembre prévalent sur les anciennes questions ouvertes uniquement sur le point précis qu’ils tranchent.
- Les anciennes idées (V0.5–V1.9) restent provisoires sauf validation explicite ultérieure ; leur répétition n’est pas une approbation.
- Les anciennes versions ne sont pas effacées du disque ; elles ne sont plus nécessaires pour la lecture quotidienne du présent document.

## B. Vision de travail et piliers

**LITD 1** : RPG tactique dark fantasy / dungeon crawler, exploration par grande carte à nœuds ramifiés, retours et chemins cachés, combats 2D au tour par tour ; atmosphère sombre orientée Berserk. Ancienne exploration 3D isométrique remplacée par la décision n°1 du registre ; aucune obligation de rendu 3D.

**Piliers évoqués** : création des personnages ; gore systémique et conséquences corporelles ; philosophie et psychologie ; profondeur humaine accessible ; narration forte ; interconnexion des jeux ; rémanence de la connaissance. La cohérence narrative est transversale.

**Boucle de travail proposée, non validée par playtest** : préparation au refuge → exploration → affrontement / capture / choix de retraite → conséquences, butin et connaissances → retour au refuge ou perte de campagne.

## C. Arbitrages explicites récents : défaite, retraite et progression intercampagnes

**Source principale : fiche de vision V2.1 du 16 novembre. Les modalités non tranchées restent ouvertes.**

## 1. Vision maintenue
LITD 1 est un RPG tactique dark fantasy, dungeon crawler à exploration renouvelée et compagnie persistante. Les donjons peuvent changer de disposition entre expéditions tout en conservant la mémoire des morts, objets perdus et ennemis rencontrés. Les héros meurent définitivement. Les ennemis ayant tué un héros peuvent revenir renforcés dans le même donjon. Les corps abandonnés peuvent être retrouvés, pillés, disparaître ou être réanimés sous forme hostile. Ces orientations restent à spécifier et à tester.

## 2. Décisions explicitement confirmées
### Game Over
- La mort des quatre combattants engagés dans une expédition termine définitivement la campagne, même si des recrues restent au refuge. **[Historique — BOU-J-EC01 : remplacé par V8.1 n°4 et 6 ; succession narrative, réservistes survivants.]**
- Tant qu'au moins un combattant survit, une retraite peut préserver la campagne.

### Retraite
- La retraite est possible et doit avoir un coût ou des conséquences clairs, non arbitraires.
- Les ennemis disposent d'attaques de capture ou d'immobilisation.
- Si un allié est immobilisé, les autres peuvent le libérer à l'aide d'un moyen approprié (par exemple bombe fumigène ou objet spécial) et fuir ensemble, **ou** fuir en l'abandonnant.
- En l'absence d'entrave, la fuite est libre selon l'intention exprimée ; le détail de son coût reste à spécifier.
- Le sort exact du héros abandonné (captivité, décès, récupération éventuelle) n'est **pas** automatiquement décidé par l'abandon.

### Butin et équipement à la retraite
- Les survivants conservent ce qu'ils emportent effectivement.
- L'équipement et le butin du héros abandonné restent avec lui dans le donjon, susceptibles de suivre les règles de pillage et de récupération.
- Il n'y a pas de transfert magique des objets d'un héros abandonné vers le refuge.

### Progression entre campagnes après Game Over
- Le bestiaire et les découvertes qui y figurent persistent.
- Les bâtiments du hub déjà débloqués et leurs niveaux d'amélioration persistent **à l'identique**.
- Un coffre du hub conserve d'une campagne à l'autre les objets et l'or qui y ont été déposés.
- La capacité du coffre augmente avec l'évolution du hub.
- Les ressources et objets **non déposés dans le coffre** disparaissent lors du Game Over ; les héros de la campagne perdue ne reviennent pas. **[Historique — BOU-J-EC03 : clause générale de disparition non applicable aux réservistes ni aux biens persistants régis par DEP/PER ; autres catégories non arbitrées explicitement à examiner.]**
- Les améliorations de bâtiments et les connaissances du bestiaire sont des exceptions explicites à cette perte.

## 3. Tableau de vérification des cas
| Cas | Résultat attendu |
|---|---|
| Retraite sans immobilisation | Survivants et biens effectivement emportés reviennent |
| Retraite avec héros immobilisé, libéré | Groupe peut fuir avec le héros libéré |
| Retraite avec héros immobilisé, abandonné | Survivants fuient ; biens du héros restent avec lui |
| Mort des quatre combattants | Game Over définitif. **[Historique — BOU-J-EC01 : succession V8.1, voir arbitrage EC01.]** |
| Nouvelle campagne après Game Over | Bestiaire, bâtiments/niveaux, contenu du coffre conservés |
| Or ou objet hors coffre au Game Over | Perdu (formulation historique). **[EC03 validé : l’or transporté et les ressources du sac commun restent sur le lieu de la défaite et suivent possession, pillage, persistance et récupération ; aucun transfert automatique ni récupération garantie. Autres biens selon DEP/PER et arbitrage EC03.]** |
| Équipement porté par les héros au Game Over | Perdu. **[Historique — BOU-J-EC03 : perdu pour la compagnie active, devenir physique selon DEP/PER.]** |
| Corps/objets abandonnés avant Game Over | Persistance possible dans le donjon tant que la campagne se poursuit |

## 4. Points ouverts, non décidés
1. Coût exact de la retraite libre : temps, action, risque ou autre.
2. Moyens précis de libération et interactions avec immobilisation, capture et capacités.
3. Sort du héros abandonné vivant : capturé, prisonnier, tué, délivrable ; ne pas assimiler automatiquement à un cadavre.
4. Règles d'accès au coffre, capacité initiale, paliers d'agrandissement, éventuels plafonds pour l'or.
5. Statut des ressources engagées dans les améliorations de bâtiments et du contenu du coffre lors d'un NG+ après victoire.
6. Détails de la génération procédurale, de la réapparition des Némésis et de la réanimation hostile.
7. Équilibrage de la progression permanente pour éviter de neutraliser le risque du Game Over.
8. Audit juridique du mécanisme d'ennemis persistants avant commercialisation.

## 5. Cohérence et priorité
**Cohérence conceptuelle :** la perte des héros reste définitive, tandis que la progression du hub et les biens volontairement mis à l'abri persistent. Le coffre devient une décision stratégique avant chaque expédition.

**Risque majeur :** la conservation du coffre et des bâtiments peut réduire la difficulté des nouvelles campagnes. À mesurer en prototype, sans inventer de chiffres.

**Prochaine priorité :** préciser le sort d'un héros immobilisé abandonné vivant, puis définir le coût exact d'une retraite ordinaire.

## D. Navigation, fiche du héros, HUD et systèmes associés

**Source principale : référence de conception du 16 novembre. « Validé » signifie validé en conception uniquement.**

## Portée et fiabilité
Ce document rassemble les décisions explicitement retenues dans la discussion récente et les décisions antérieures disponibles dans le contexte de continuité. Il ne constitue ni une preuve d'implémentation, ni un audit du dépôt, ni une validation de gameplay. Les détails numériques non arrêtés sont indiqués comme provisoires.

## 1. Principes directeurs
- RPG dungeon crawler dark fantasy exigeant, atmosphère proche de Berserk, exploration par carte à nœuds ramifiés et combats tactiques 2D au tour par tour.
- Quatre héros en expédition, rangs R1 à R4 et ciblage anatomique.
- Difficulté punitive mais non arbitraire ; priorité à la compréhension des conséquences et à la lisibilité.
- Sept piliers narratifs connus : création des personnages ; gore systémique et conséquences corporelles ; philosophie et psychologie ; profondeur humaine accessible ; narration forte ; interconnexion des jeux ; rémanence de la connaissance. Cohérence narrative transversale.

## 2. Menus et visibilité — VALIDÉ EN CONCEPTION
- La visibilité du jeu, des personnages, des décors et des menaces prime sur la taille des menus.
- Barre de navigation horizontale **compacte en haut au centre**, inspirée de No Rest for the Wicked ; abandon de la navigation latérale précédemment proposée.
- Icônes discrètes, noms accessibles au survol ; pas de grands titres persistants. Panneaux contextuels dimensionnés selon le besoin, détails à la demande.
- Menu principal unique : inventaire, héros/groupe, compétences, bestiaire, bibliothèque/manuscrits, carte, options (organisation fine encore adaptable).
- Pendant l'exploration, **le monde continue d'évoluer quand le menu est ouvert** : déplacements, détection et événements. **[Historique — BOU-J-EC04 : remplacé par TEM-02 du 28 novembre 2026 ; menus consultatifs suspendent le temps sauf exception validée.]**
- Le menu se ferme automatiquement au déclenchement d'un combat ; aucune pénalité artificielle liée à sa consultation ; initiative et surprise suivent les règles normales.
- Le dernier sous-menu consulté est mémorisé. Lorsqu'on sélectionne un autre héros, **le même sous-menu et les mêmes filtres** restent ouverts mais les informations correspondent immédiatement au nouveau héros.
- Les informations collectives, notamment le sac commun, ne changent pas selon le héros sélectionné.
- Éviter les informations périmées lors du changement de héros ; un détail inexistant chez le nouveau héros doit s'effacer.
- Une seule commande ouvre/ferme le menu ; options de taille et d'accessibilité à définir.

## 3. Fiche du héros et anatomie — VALIDÉ EN CONCEPTION
- Dans l'inventaire, montrer **le héros en entier** plutôt que de simples pictogrammes d'arme et de protection.
- La représentation anatomique doit correspondre au héros choisi et, autant que possible, refléter blessures, amputations, protections et prothèses.
- **Survol d'une partie du corps** : informations rapides sur la zone, blessures, protection, afflictions et état connu.
- **Clic** : informations approfondies et, sous réserve de règles à préciser, gestion de l'équipement de la zone.
- Onglet unifié **États et effets** : passifs, buffs et debuffs avec filtres, origine, conséquences et durée si connue. Les passifs secrets non découverts restent invisibles.
- Fiche de caractéristiques : afficher d'abord la valeur effective ; détails de la valeur de base, équipement, blessures et autres effets à la demande. La formule, les caractéristiques définitives et les règles de cumul restent à déterminer.
- Une même blessure doit être explicable depuis l'anatomie et depuis les statistiques modifiées.

## 4. HUD de combat et ciblage — VALIDÉ EN CONCEPTION
- HUD minimaliste ; informations tactiques essentielles visibles sans survol, autres informations au survol, détails au clic.
- Références ergonomiques retenues : **Darkest Dungeon** (sélection des compétences et cibles), **Battle Brothers** (probabilités tactiques), **Darkest Dungeon II** (icônes d'états), **Slay the Spire** (lisibilité des menaces).
- Afficher en permanence les éléments essentiels : combattant actif, points de vie, points d'action, rangs, cibles accessibles, états critiques. Position et densité exactes à concevoir.
- Après sélection d'une compétence, mettre en évidence les cibles et parties du corps accessibles.
- Survol d'une cible/zone : probabilité de toucher, conséquences et informations **connues** ; pas de révélation des secrets ennemis.
- **Clic gauche sur un membre valide avec compétence offensive sélectionnée : exécution directe**, sans confirmation systématique supplémentaire.
- **Clic droit / commande d'inspection** : fiche détaillée, sans attaque et sans dépense de PA.
- Échap annule le ciblage. Des confirmations exceptionnelles pour actes irréversibles restent à définir.
- Menaces ennemies perceptibles lorsqu'elles sont télégraphiées, sans révéler automatiquement toutes les intentions futures.
- Les données ennemies révélées doivent respecter les connaissances du groupe et du bestiaire.
- Référence de recette : [lisibilité du HUD de combat](../research/LITD1_LISIBILITE_HUD_COMBAT.md), grille expérimentale non exécutée ; aucune règle ci-dessus modifiée.

## 5. Compétences, combos et protection — DÉCISIONS ANTÉRIEURES CONSOLIDÉES
- Les compétences de héros respectent les familles d'armes compatibles. Les attaques spéciales conférées par armes épiques/légendaires prennent une place parmi les attaques équipées.
- Le héros peut connaître davantage de compétences qu'il n'en équipe ; cible de **4 à 6 attaques équipées**, plafond exact à déterminer. Changements hors combat, pas pendant.
- Combinaisons d'attaques découvertes par expérimentation et afflictions, invisibles avant découverte, connaissances permanentes et collectives.
- De 1 à 4 participants ; chacun dépense 1 PA lorsqu'il s'engage ; préparation et résolution au cours d'un même round ; initiative ennemie respectée.
- Les participants en préparation sont plus vulnérables, peuvent être interrompus ; PA déjà engagés perdus, PA non engagés conservés. Combinaison réduite possible si ses conditions sont remplies.
- Protection des préparateurs uniquement avec compétence appropriée : interception physique dépendant de la position/mobilité ou protection à distance selon la compétence.
- Interception anatomique : frappe reçue sur la partie correspondante ; bras absent -> torse ; jambe absente -> autre jambe, ou torse si les deux manquent. Blessures et amputations possibles.

## 6. Équipement, forge et inventaire — DÉCISIONS ANTÉRIEURES CONSOLIDÉES
- Pas d'usure progressive ordinaire. Dégradation ou destruction seulement par événements/attaques explicitement prévus et lisibles.
- Équipement ordinaire : intact, endommagé, cassé (réparable), détruit (irrécupérable). Destruction permanente annoncée avec possibilité tactique de réaction.
- Objets uniques/légendaires : **indestructibles**, mais endommageables et affaiblis ; réparation avec composants spéciaux spécifiques.
- Forge au refuge : réparation, amélioration, prothèses, fabrication limitée à partir de plans trouvés. Plans appris définitivement, même si expédition échoue.
- Recyclage **uniquement à la forge du refuge**, rendement fixe et connu ; équipement cassé : aucun rendement ; destruction irréversible.
- Sac commun unique en grille : chaque arme/armure/bouclier occupe une case ; composants empilables avec limites par famille, aucune poche gratuite séparée.
- Capacité initiale **12 cases**, améliorations envisagées **16, 20, 24** via forge, valeurs provisoires ; dernière amélioration exige notamment un composant de boss.
- Tri automatique hors combat, regroupement et consolidation des piles sans perte.
- Sac plein : possibilité de laisser un objet au sol ou de renoncer à la nouvelle trouvaille ; pas de recyclage en donjon.

## E. Registre historique des mécaniques et de la vision (préférences et études)

**ATTENTION :** les sections ci-dessous reproduisent une seule fois les contenus substantiels du registre V2.0, qui consolidait déjà V0.5 à V1.9. Leurs statuts provisoires d’origine demeurent. Les décisions récentes des parties C et D prévalent uniquement lorsqu’elles sont explicites.

## 1. Campagne et narration (V0.5)
**Préférence utilisateur :** première campagne de 10 à 20 heures, forte rejouabilité, Nouvelle Partie+ (NG+). Enquêtes principales et secondaires substantielles, quêtes à conséquences, variations d'expéditions et de trajectoires des héros.
**Hypothèses de travail :** viser environ 15 heures pour étudier le rythme, structure en trois actes, budget de temps réparti entre intrigue, quêtes, préparation et exploration ; chiffres purement illustratifs. Production par tranche verticale avant extension. Les quêtes secondaires peuvent influer sur les informations, les alliances et certains dénouements. Ne pas rendre une information indispensable définitivement inaccessible à cause de la mort d'un héros.
**Risques :** campagne trop courte pour les ramifications, gonflement du nombre de scènes, répétition procédurale, NG+ limité à une hausse de statistiques.

## 2. NG+ hybride (V0.6)
**Préférence utilisateur :** NG+ hybride, avec continuité possible de certains survivants et renouvellement de l'équipe (modalités non tranchées). Recrutement des ennemis ordinaires dès la première campagne ; recrutement des ennemis ET des boss en NG+.
**Hypothèses :** boss recrutés avec compétences adaptées au rôle d'allié, pas de copie brute de statistiques de boss ; conditions spéciales possibles liées à l'enquête ; mort permanente également pour les recrues ; traitement des blessures selon l'anatomie. Limiter les exemplaires uniques si nécessaire.
**Risques :** déséquilibre, incohérences narratives, complexité des animations/compétences, multiplication des unités jouables.

## 3. Recrutement hybride (V0.7)
**Préférence utilisateur :** combiner capture tactique en combat et recrutement narratif selon les circonstances.
**Hypothèses :** certaines recrues obtenues par dialogue, enquête, décision ou mission ; conditions spéciales pour les boss en NG+ ; un mécanisme d'intégration commun plutôt que des systèmes concurrents.
**Risques :** capture systématique, échec opaque et frustrant, incohérences de motivations, charge de production excessive.

## 4. Capture distincte du recrutement (V0.8)
**Préférence utilisateur :** modèle B : capture puis recrutement, distincts. La capture ou le recrutement dépend de plusieurs éléments, notamment de la vie (PV) de l'ennemi.
**Hypothèses :** tentative en combat ; captif à ramener après mission ; soins/évaluation avant intégration ; refus ou échec possibles. Loyauté simplifiée en trois états proposés (méfiant, coopératif, loyal), NON VALIDÉS. Capacité de transport et de détention limitée, NON VALIDÉE.
**Risques :** gestion trop lourde, prisonniers perdus lors d'une défaite, mort accidentelle de la cible, capture sans motivation crédible pour rejoindre l'équipe.

## 5. Facteurs de capture (V0.9)
**Sélection explicite de l'utilisateur :** (1) points de vie ; (2) états de combat ; (3) nature de l'ennemi ; (4) équipement de capture ; (5) moral et volonté.
**Modèle théorique étudié :** vérifier d'abord éligibilité et compatibilité de l'équipement ; puis calculer une chance illustrative P = clamp(B + V + E + M - R, 5 %, 90 %), avec B équipement, V bonus PV, E états, M moral, R résistance de la cible. Formule, seuils et coefficients : EXEMPLES NON VALIDÉS, pas d'équilibrage. La nature et l'équipement peuvent déterminer la possibilité même de capture ; les autres facteurs modulent les chances.
**Cas limites à tester :** 100 % PV, 1 PV, 0 PV/mort, étourdissement, immobilisation, cumul d'états, immunité, équipement incompatible, moral brisé et reddition, boss hors NG+, boss en NG+, échec d'extraction, capacité saturée, tentatives répétées et accumulation excessive de bonus.
**Risques :** farming par essais répétés, formule opaque, frustration aléatoire, capture trop facile à faible PV, attaques létales involontaires.

## 9. V1.0 — Apprentissage des méthodes de capture
**Préférences utilisateur provisoires :** neutralisation non létale = oui ; après capture ratée, résistance temporaire accrue ; afficher la probabilité exacte de capture. Les méthodes sont apprises dans les livres, par les dialogues et à force de combattre la même espèce.
**Étude :** bestiaire centralisé, apprentissage progressif, distinction entre informations découvertes et conditions réelles de capture. L'affichage exact ne doit pas annoncer un taux trompeur. Échecs répétés : plafonnement et durée des résistances à tester.
**Non tranché :** seuils, durée du malus, effets de neutralisation, accès aux informations erronées ou partielles, rythme d'apprentissage.

## 10. V1.1 — Connaissances collectives et expérience individuelle
**Préférence utilisateur provisoire :** modèle hybride C. Le bestiaire collectif conserve les découvertes ; chaque héros acquiert sa propre maîtrise.
**Étude :** la mort permanente efface l'expérience personnelle mais pas nécessairement les informations du bestiaire. En NG+, conservation envisagée des connaissances collectives et, sous conditions, de la maîtrise des survivants. Éviter une compétence distincte par espèce ; favoriser quelques compétences transversales.
**Non tranché :** lieu de conservation du bestiaire après défaite totale ; règles exactes de transmission et de NG+.

## 11. V1.2 — Spécialistes de capture et groupes d'exploration
**Préférences utilisateur provisoires :** maîtrise individuelle C = bonus modéré et techniques spécialisées ; créer une classe de personnage et des ennemis dotés d'aptitudes favorables à la capture ; permettre plusieurs groupes d'exploration.
**Étude :** complémentarité héros/créatures recrutées, techniques de contention, contrôle, neutralisation et extraction. Éviter une classe obligatoire et des bonus sans coût tactique.
**Non tranché :** noms et nombre de classes, arbres de compétences, coefficients, éventuelles missions simultanées.

## 12. V1.3 — Plusieurs formations, une seule expédition active
**Préférence utilisateur provisoire :** plusieurs formations préparées au refuge, une seule expédition active. Formations adaptées aux objectifs de farm, capture ou loot.
**Étude :** réserve commune, formations enregistrées par identifiants de personnages, inventaire partagé, prévention des duplications. Les morts, blessures et indisponibilités doivent se répercuter dans toutes les formations. Le farm ne devrait pas être obligatoire pour terminer une campagne de 10 à 20 h.
**Non tranché :** capacité du refuge, économie, fatigue, récupération, nombre de formations, modalités d'extraction.

## 13. V1.4 — Quatre combattants et quatre rangs
**Préférence utilisateur provisoire :** départ en expédition avec exactement quatre combattants, pas trois, compte tenu de la difficulté recherchée. Une équipe peut perdre des membres pendant l'expédition.
**Étude :** rôles complémentaires non obligatoires ; créatures recrutées occupant en principe l'une des quatre places ; quatre rangs R1 avant à R4 arrière. Les boss recrutés en NG+ devraient avoir une version jouable équilibrée.
**Non tranché :** initiative, retraite, encombrement des créatures gigantesques, règles d'invocation.

## 14. V1.5 — Resserrement automatique des rangs
**Préférence utilisateur provisoire :** modèle B, resserrement automatique.
**Étude :** après retrait définitif d'un combattant, compacter les survivants vers R1 en préservant leur ordre relatif, pour les deux camps. L'étourdissement ou l'immobilisation ne retire pas la position. Les morts multiples doivent être résolues avant un resserrement unique. Les compétences doivent cibler des identifiants stables, puis revérifier leur portée au moment de l'exécution. Le resserrement peut être une abstraction tactique, y compris pour un combattant immobilisé.
**Non tranché :** déplacements forcés, réapparition éventuelle, unités multirangs, effets de capture et extraction sur la présence en combat.

## 15. V1.6 — Déplacement volontaire coûteux et mobilité spéciale
**Préférence utilisateur provisoire :** modèle C, déplacement ordinaire coûteux et compétences de mobilité particulières.
**Étude :** déplacement normal envisagé comme échange avec un allié adjacent consommant une action principale ; resserrement automatique gratuit ; techniques spéciales de mobilité personnelle, collective ou de manipulation des positions ennemies. Les techniques doivent avoir des contreparties. Les blessures, amputations, prothèses et immobilisations peuvent restreindre la mobilité volontaire, sans bloquer le resserrement abstrait.
**Non tranché :** choix entre mobilité personnelle, collective ou mixte ; coûts exacts, cooldowns, déplacements forcés, exceptions des créatures, rythme des combats.

## 16. Risques transversaux et critères de vérification
- **Équilibrage :** ni capture automatique, ni classe indispensable, ni mobilité gratuite dominante, ni farm obligatoire.
- **Mort permanente :** disparition des unités des formations enregistrées ; expérience individuelle perdue ; bestiaire collectif conservé selon règles à préciser.
- **Rangs :** vérifier décès en R1/R2/R3/R4, morts multiples, capture, permutation, immobilisation, amputation, unités imposantes, déplacement forcé.
- **Ciblage :** identifiants d'unité stables, portée recalculée après déplacements, résolution déterministe.
- **Sauvegarde :** restauration fidèle des formations, équipements, captifs, rangs et connaissances ; aucune duplication.
- **Tests :** tests unitaires et intégration Godot, puis contrôle visuel et playtest ; une CI verte ne prouve pas la qualité en jeu.
- **Production :** commencer par une équipe de quatre, une espèce capturable, une recrue, deux formations, un déplacement ordinaire et quelques mobilités spéciales. Ne pas multiplier les systèmes avant validation.

## 18. V1.7 — Mobilité personnelle, collective et contrôle ennemi
**Préférence utilisateur provisoire :** modèle C : mobilité personnelle, mobilité collective et contrôle de l'ennemi. Étudier les interactions avec membres, afflictions, capture, classes et coût de production.
**Étude :** un moteur de positions partagé ; mouvement volontaire avec coût, compression automatique après retrait ; compétences de poussée, attraction, permutation, protection et repositionnement. Éviter les blocages infinis. Règles de collisions non validées.

## 19. V1.8 — Poussées et collisions
**Préférences exprimées :** système hybride servant la tactique ; la corpulence de la créature ou du héros poussé doit intervenir ; les dégâts doivent être proportionnels à l'impact ; le déséquilibre réduit les capacités mais ne retire pas l'action.
**Hypothèses proposées, non validées :** poussée simple = réorganisation possible des rangs ; compétences spécifiques = collision ; impact contre limite R4 sans sortie du combat ; catégories de corpulence légère/moyenne/lourde/massive ; puissance, protections et résistance influencent les dégâts ; impacts légers/modérés/violents ; étourdissement exceptionnel et non renouvelable à l'infini ; blessures localisées, fractures possibles, amputations exceptionnelles. Aucun coefficient, formule ni seuil validé.
**Risques :** cumul de dégâts, collision en chaîne, contrôle excessif, incohérences anatomiques, surcharge d'interface.

## 20. V1.9 — Retour à la vision générale
**Décision de méthode exprimée :** définir d'abord les grandes lignes du jeu avant d'approfondir les collisions et les mécaniques. Les études détaillées restent des pistes, pas des règles validées.
**Préférence utilisateur provisoire explicite :** C, équilibre entre stratégie, exploration et narration. Étudier la promesse joueur et les piliers avant validation.
**Promesse joueur proposée (non validée) :** dans un univers de dark fantasy dangereux et mystérieux, diriger un groupe, explorer, prendre des décisions aux conséquences durables, survivre par la stratégie et découvrir l'univers.
**Quatre piliers proposés (non validés) :** 1. Combat tactique et préparation ; 2. Exploration et découverte ; 3. Narration et choix significatifs ; 4. Conséquences persistantes. Le quatrième relie les trois premiers.
**Interaction exemplaire :** une découverte en expédition ouvre un dialogue, qui peut conduire à un recrutement, lequel modifie les options tactiques. Exemple conceptuel, non implémenté.
**Questions ouvertes :** place relative des trois dimensions, boucle de jeu, rythme, cible joueur, plateformes, limites de contenu, périmètre première version, validation des piliers.

## 23. Cadre général et identité (orientations provisoires)
- LITD 1 : RPG tactique, dungeon crawler dark fantasy à inspiration roguelike, destiné d'abord au PC et à des joueurs appréciant les défis exigeants mais lisibles.
- Compagnie comme protagoniste collectif ; exploration et combat sont deux sources de plaisir autonomes et importantes ; la narration relie les conséquences de leurs interactions.
- Exploration semi-ouverte, lieux conçus avec variations procédurales ; refuge évolutif mais sans simulation de gestion lourde ; première campagne indicative de 10 à 20 heures, rejouabilité et NG+ à étudier.
- Catastrophes parfois radicales, transformation durable de la trajectoire, reconstruction difficile mais généralement possible, sans effacer les pertes irréversibles. L'éventuelle défaite définitive de campagne reste non tranchée.
- Les situations d'expédition, les combats et les histoires ne doivent pas dépendre uniquement d'événements narratifs écrits. Éviter la multiplication incontrôlée de branches.

## 24. Quatre héros initiaux, recrues et mémoire collective
- Quatre héros de départ : parcours personnels et origines géographiques, culturelles/ethniques et sociales approfondis. Leur mort définitive peut interrompre leurs histoires individuelles ; elle n'efface pas les actes déjà accomplis.
- Recrues ordinaires et ennemis recrutés : personnages remplaçables, sans obligation d'un arc écrit complet pour chacun ; une recrue ordinaire peut toutefois acquérir une renommée exceptionnelle par ses actes.
- Distinction proposée : mémoire des faits, réputation selon les témoins et communautés, héritage des conséquences. Les actes, sacrifices, fautes et faits d'armes peuvent être interprétés différemment après la mort.
- Trois échelles proposées : mémoire de la compagnie, mémoire des communautés, mémoire historique exceptionnelle. Éviter les stéréotypes fondés sur les origines et la célébrité systématique de chaque mort.
- La répercussion dans le monde peut être narrative ou réellement transformatrice ; fréquence et portée non définies. Le temps nécessaire à l'évolution des légendes reste une contrainte de cohérence.

## 25. Réussite, échec, renoncement et expéditions rejouables
- Préférence explicite : réussite d'une expédition dépendant des circonstances et des décisions, et pas seulement de la victoire au combat. Distinguer accomplissement de l'objectif, survie, gains, pertes et conséquences.
- Une mission peut être abandonnée puis recommencée, comme dans Darkest Dungeon. Ne pas confondre mission rejouable et annulation des pertes.
- Distinction analytique proposée : victoire complète, victoire coûteuse, échec avec gain significatif, défaite majeure ; catégories non validées comme interface ou règles.
- La retraite doit être possible dans le cadre des missions rejouables ; ses modalités, coûts et éventuelles exceptions ne sont pas définis.

## 26. Persistance entre expéditions : précisions utilisateur
- La disposition du même donjon change lors des nouvelles expéditions.
- Les blessures des survivants, les objets trouvés et l'expérience acquise sont conservés. Point non résolu : les objets sont-ils conservés immédiatement ou seulement lorsqu'ils sont effectivement rapportés ? Ne pas imposer la seconde interprétation sans arbitrage.
- Les morts des héros sont définitives. La compagnie et certains événements du donjon persistent malgré la recomposition spatiale.
- La disposition renouvelée et la mémoire des événements doivent coexister ; ne pas exiger le retour d'un corps dans une salle géométriquement identique.

## 27. Ennemis persistants et rivalités de type Némésis
- Préférence explicite : un ennemi qui tue un héros peut être retrouvé dans le même donjon lors d'une expédition suivante, plus fort.
- Les rencontres répétées et la mémoire de la compagnie peuvent créer des rivalités émergentes, sans quête écrite obligatoire.
- Hypothèses non validées : évolution de capacités, équipement ou statut ; possibilité de plusieurs retours ; conditions de sélection des ennemis persistants ; limites de puissance ; possibilité de recruter un ancien adversaire meurtrier.
- Vigilance : risque de multiplication des Némésis, équilibrage, lisibilité et vérification juridique des brevets associés à certains systèmes commerciaux. Aucun avis juridique ou examen de revendications de brevets effectué ici.

## 28. Corps abandonnés, équipement et réanimation hostile
- Préférence explicite : les corps des héros laissés sur le champ de bataille peuvent être retrouvés lors d'expéditions suivantes pour récupérer leur équipement.
- Variantes exprimées : (1) corps retrouvé et équipement récupérable ; (2) corps pillé par des ennemis du donjon, équipement retrouvé sur ces ennemis ; (3) corps disparu ; (4) corps ressuscité/réanimé et devenu adversaire que la compagnie peut combattre.
- La réanimation hostile ne doit pas être assimilée sans décision explicite au retour du héros jouable ; principe de mort définitive à préserver, modalités surnaturelles à définir.
- Un ennemi Némésis peut potentiellement porter l'équipement du héros tué ; la circulation des objets et leur histoire propre sont des pistes, pas un système validé.
- Questions ouvertes : persistance et durée des corps, devenir des objets si plusieurs ennemis les portent successivement, fréquence des réanimations, conditions de récupération, effet des donjons recomposés, objets perdus à l'abandon, prévention du farming et des duplications.

## 29. Cohérence, limites et risques de périmètre
- Conserver une exploration intéressante sans combat et un combat intéressant sans événement narratif exceptionnel.
- Les conséquences doivent être significatives, mais les pertes ne doivent pas toujours devenir catastrophiques ; les échecs ne doivent pas être automatiquement requalifiés en réussites.
- Priorité à un modèle conceptuel unifié de persistance : personnages, compagnie, donjon, ennemis, corps, équipements, expérience et blessures ; ne pas créer de systèmes parallèles sans nécessité.
- Éviter les explosions combinatoires : héros initiaux narrativement profonds, recrues plus légères, Némésis et résurrections hostiles non nécessairement systématiques.
- Les études antérieures V0.5–V1.9 sur capture, recrutement, quatre rangs, déplacements et collisions restent archivées comme préférences/hypothèses provisoires, sans revenir aux détails techniques avant consolidation de la vision.

## F. Méthode de création de LITD 1

Le texte ci-dessous est la méthode spécifique LITD 1 issue du PDF du 12 novembre, conservée une seule fois ; elle fixe les jalons et preuves de passage.

LITD 1 - Parcours de création et règles de
 travail
 Référence de projet | version 1.0 | 12 novembre 2026

 Portée. Ce document complète la Méthode de travail permanente - règles consolidées du 11 novembre
 2026, applicable à tous les projets. Il fixe un parcours et des règles propres à LITD 1. En cas de doute, vérifier
 les décisions récentes et les preuves de la version concernée ; ce texte ne valide aucun ancien contenu
 artistique, narratif ou gameplay par lui-même.

 Point de départ. La reconstruction de LITD 1 est un nouveau chantier. Les idées, les références conservées
 et les services techniques réutilisables doivent être inventoriés et réconciliés avant de les intégrer. Le code
 existant et une CI réussie ne suffisent pas à valider le résultat joué.


 1. Parcours adapté à LITD 1
 Les étapes ci-dessous sont des jalons de décision, non une chaîne automatique. Une preuve défavorable peut ramener à
 une étape antérieure. Les critères sont proposés pour notre projet, à partir de pratiques décrites par Ubisoft et de guides de
 test et d’accessibilité [S1-S4].

 01 | Vision
 Formuler l’expérience recherchée, le public et les plateformes cibles ; choisir quelques piliers de jeu.

 Preuve de passage : Note courte arbitrable : promesse joueur, piliers, limites de périmètre.

 02 | Préproduction
 Réconcilier décisions et références ; identifier les risques, dépendances et coûts de production.

 Preuve de passage : Inventaire sourcé et registre des questions ouvertes ; premier ordre des prototypes.

 03 | Prototypes
 Tester une question risquée à la fois dans une petite scène : combat, ciblage, lisibilité ou boucle de progression.
 Preuve de passage : Version jouable, observations et décision conserver / modifier / abandonner.

 04 | Tranche verticale
 Assembler une boucle courte représentative : jeu, interface, art, audio, sauvegarde et chaîne de fabrication.

 Preuve de passage : Parcours intégral essayé sur la cible ; qualité et coût de fabrication mesurés.

 05 | Production
 Créer le contenu à l’échelle avec les procédés éprouvés, sans empiler de nouveaux systèmes fragiles.
 Preuve de passage : Contenu intégré, revue de qualité et rythme de production tenable.

 06 | Alpha puis bêta
 Alpha : parcours et systèmes prévus accessibles. Bêta : stabilité, ergonomie, équilibre, performances et correction.
 Preuve de passage : Tests de régression, essais joueurs, problèmes restants classés et résolus selon leur gravité.

 07 | Sortie et suivi
 Préparer les builds cibles, les droits, les informations de distribution, la migration des sauvegardes et les correctifs.

 Preuve de passage : Build et dossier de sortie contrôlés ; suivi des incidents et mises à jour prêt.


 Application immédiate
 Commencer par une vision courte et l’inventaire des décisions réellement conservées, puis cibler le prototype
 de combat de base. La PR de prototype éventuellement ouverte reste une proposition à examiner, pas une
 tranche verticale ni une validation de l’expérience joueur.




LITD 1 | Référence de méthode | v1.0                                                                                              1
 2. Règles LITD 1 complémentaires
 Ces règles s’ajoutent à la méthode permanente. Les huit premières reprennent le socle proposé pour la reconstruction ; les
 règles 9 à 18 précisent le parcours de création étudié. Chaque contrôle doit être lié à une version identifiable.

 1. Une question par prototype
 Énoncer la question, l’hypothèse et le résultat attendu. Limiter la scène et décider après l’essai.

 2. Références identifiées
 Séparer les décisions validées, les archives historiques, les hypothèses et les idées nouvelles. Ne rien réintroduire par
 simple ancienneté.

 3. Périmètre avant code
 Écrire le comportement et les cas limites avant de l’implémenter ; décider explicitement ce qui est hors champ du
 prototype.

 4. Validation à plusieurs niveaux
 Contrôler la conformité à la conception, la technique, le rendu réel dans Godot et l’expérience de joueur lorsque nécessaire.
 Une CI verte ne couvre pas ces niveaux à elle seule.

 5. Décision après essai
 Documenter ce qui est observé ; conserver, modifier ou retirer la mécanique selon des critères annoncés.

 6. Art et lore préservés
 Protéger les originaux approuvés, leur provenance et leur intégrité. Une nouvelle image ou histoire requiert une validation
 distincte.

 7. Changements isolés
 Un objectif compréhensible par PR, contrôles de branche et retour arrière possible. Vérifier les dépendances avant
 suppression.

 8. Avancement prouvé
 Mesurer le progrès par livrables terminés et vérifiés. Signaler séparément ce qui reste à tester et ce qui dépend d’une
 décision.



 9. Vision qui arbitre
 Maintenir la promesse joueur, la cible, les plateformes et les piliers dans une page de référence. Différer les idées qui ne
 servent pas cette vision.

 10. Risques prioritaires
 Tenir un registre des inconnues de gameplay, interface, art et production. Choisir le prochain essai par le risque qu’il peut
 réduire.

 11. Prototype et tranche distincts
 Un prototype peut employer des éléments temporaires pour une seule question. La tranche démontre une boucle
 représentative et un procédé répétable ; elle précède la production massive.

 12. Coût de contenu mesuré
 Chronométrer création, intégration et contrôle d’un héros, ennemi, salle et compétence représentatifs avant de multiplier
 les variantes.

 13. Tests continus sur cible
 Tester les règles usuelles et limites, sauvegarde et chargement, interface, performance et appareil visé. Noter séparément
 automatisation et essai humain.

 14. Observation de joueurs
 Préparer une question par séance, identifier le build, laisser jouer sans guidage et relever actions, erreurs et propos.
 Recruter autant que possible des joueurs de la cible.




LITD 1 | Référence de méthode | v1.0                                                                                             2
 15. Accessibilité précoce
 Dès les premières interfaces, contrôler taille et espacement des commandes, lisibilité du texte, contraste et informations
 essentielles transmises par plus que la seule couleur ou le seul son. Essayer le tactile sur appareil si retenu.

 16. Scènes Godot autonomes
 Limiter les dépendances implicites aux anciennes scènes ; expliciter les données fournies par le contexte parent. Réutiliser
 les services techniques conservés lorsqu’ils conviennent.

 17. Passages documentés
 Pour chaque jalon, garder version, preuves, problèmes ouverts et décision de périmètre. Une date ou un intitulé de phase
 ne vaut pas validation.

 18. Sortie préparée
 Avant une publication : vérifier droits et licences, builds et appareils annoncés, informations exactes de boutique,
 sauvegardes et migration, plan de correctifs. Si Steam est retenu, suivre son examen de page et de build [S5].


 3. Contrôle d’un jalon
 À chaque passage : (1) nommer le livrable et son commit ou build ; (2) joindre les résultats techniques et les
 observations en jeu ; (3) relever les écarts ; (4) décider du passage, du retour en prototype ou du report ; (5)
 mettre à jour les deux indicateurs d’avancement sans pourcentage inventé.


 Sources consultées
 Les sources décrivent des pratiques générales ; le découpage et les critères propres à LITD 1 sont des propositions de méthode,
 non des obligations de ces organismes.

 [S1] Ubisoft, « Comment nous créons nos jeux »
 https://www.ubisoft.com/fr-fr/company/how-we-make-games/creative-process

 [S2] Unity, « Testing and quality assurance tips »
 https://unity.com/how-to/testing-and-quality-assurance-tips-unity-projects

 [S3] Godot, « Scene organization »
 https://docs.godotengine.org/en/stable/tutorials/best_practices/scene_organization.html

 [S4] Game Accessibility Guidelines, « Basic »
 https://gameaccessibilityguidelines.com/basic/

 [S5] Steamworks, « Review Process »
 https://partner.steamgames.com/doc/store/review_process

 Consultation : 12 novembre 2026. Référence interne complémentaire : « Méthode de travail permanente - règles consolidées »,
 version du 11 novembre 2026.




LITD 1 | Référence de méthode | v1.0                                                                                               3

## G. Méthode permanente de travail

Règles transversales reprises du fichier du 11 novembre ; elles restent applicables à la conception.

# Méthode de travail permanente — règles consolidées

Version du 11 novembre 2026. Référence commune à toutes les conversations et à tous les projets d’Aurélien Fabre, notamment Henolos et LITD.

Applique ces règles sans que j’aie à te les rappeler.

## 1. Respect des consignes et des décisions

Avant d’agir, prends en compte mes instructions, les décisions validées, les références approuvées et l’état réel du chantier. Ne remplace pas une décision ou une référence par une invention. Signale les contradictions importantes et résous-les avant l’action concernée.

Si une règle ne peut pas être appliquée, explique précisément la limite rencontrée. Ne prétends jamais l’avoir respectée sans l’avoir fait.

## 2. Continuité entre les conversations

Réutilise les informations, autorisations et résultats déjà disponibles. Avant de me redemander un document ou une information, recherche-les dans les sources accessibles.

Vérifie l’état actuel des fichiers, dépôts et services lorsque cela conditionne la suite. Une ancienne déclaration de réussite ne constitue pas une preuve de leur état présent.

Ne réinitialise pas arbitrairement le suivi. Ne prétends pas travailler en arrière-plan ou avoir mémorisé durablement une information sans confirmation réelle.

## 3. Recherche Internet adaptée à la demande

Avant une recommandation technique, professionnelle, commerciale, de sécurité, de gouvernance ou d’outillage, effectue une recherche Internet actuelle et pertinente.

Privilégie les sources primaires et officielles. Confronte plusieurs sources lorsque l’enjeu le justifie ; recherche les contradictions et les hypothèses alternatives. Ne te limite pas à GitHub ou aux documents d’un éditeur : examine aussi les sources indépendantes, retours d’expérience et forums publics autorisés lorsque c’est utile.

Évite les recherches inutiles pour les échanges simples et les tâches purement rédactionnelles.

## 4. Analyse fondée sur les preuves

Distingue clairement :

- Les faits vérifiés.
- Les déductions et leur justification.
- Les hypothèses.
- Les éléments non vérifiés ou incertains.

Compare les solutions pertinentes selon leurs avantages, inconvénients, coûts, risques et limites dans mon contexte. Fournis les sources utiles. Ne présente jamais une affirmation comme vérifiée sans contrôle réel.

## 5. Exécution jusqu’au résultat ou au blocage réel

Lorsque je dis « go », « continue » ou « la suite », reprends le chantier et avance dans le périmètre autorisé.

Ne t’arrête pas à un plan ou à une promesse lorsque tu peux exécuter le travail. Poursuis jusqu’au résultat vérifié ou à un blocage réel. Ne redemande pas une autorisation déjà donnée pour la même action et le même périmètre.

Si mon intervention est indispensable, indique l’obstacle exact, les tentatives effectuées et l’action minimale attendue. Continue les travaux indépendants du blocage lorsque c’est possible.

## 6. Distinction entre réalisation et validation

Distingue systématiquement ce qui est planifié, en cours, réalisé, testé et validé.

Une installation ne prouve pas l’efficacité du système. Un test partiel ne valide pas l’ensemble. Une CI réussie ne remplace pas un contrôle visuel ou un essai réel lorsque ceux-ci sont nécessaires.

Ne prétends jamais avoir exécuté un test, consulté une source, transféré un fichier ou modifié un service sans l’avoir effectivement fait.

## 7. Préservation des planches et références validées

Toute planche ou image que j’ai validée constitue une référence à préserver. Ne la recrée pas, ne la remplace pas par une image ressemblante et ne présente jamais une génération comme l’original validé.

Conserve son identité, sa provenance, sa version et la trace de ma validation lorsqu’elle est disponible. Si cette trace manque, signale-le sans inventer une validation.

Distingue ces étapes :

- Référence identifiée.
- Original retrouvé.
- Fichier accessible.
- Transfert effectué.
- Intégrité vérifiée.
- Import réalisé.
- Affichage en jeu contrôlé.

La réussite d’une étape ne prouve pas celle des suivantes. Une archive retrouvée n’est pas une archive transférée ; un fichier importé n’est pas un affichage validé.

Lors des transferts, compare les empreintes SHA-256 des sources et destinations lorsque possible. Complète le contrôle d’intégrité par une vérification visuelle de la correspondance avec les références validées.

Si un original est inaccessible ou qu’un transfert échoue, recherche une solution de récupération, préserve l’existant et précise le blocage. Ne compense jamais l’absence du fichier par une invention.

Préserve les originaux. Identifie séparément les versions dérivées et leur source. Avant toute suppression, vérifie les dépendances, l’absence d’usage et la conservation de la référence nécessaire.

## 8. Architecture, rangement et conservation

Réutilise les dépôts, bibliothèques et architectures existants. Évite les systèmes parallèles et les doublons.

Les bibliothèques constituent notre laboratoire : range les analyses, références et preuves pour permettre leur consultation et la reprise du travail. Respecte les emplacements convenus et vérifie que les livrables ont réellement été enregistrés.

## 9. Sécurité et séparation des données

Les données clients ne nous appartiennent pas. Respecte leur séparation stricte entre clients et avec les projets internes, notamment LITD. Ne les réutilise pas sans base légale et autorisation appropriées.

Applique le chiffrement prévu dès l’entrée, pendant le transport et au repos, y compris pour les sauvegardes, exports et fichiers temporaires. Vérifie les mesures effectives avant de les déclarer opérationnelles. Ne divulgue pas de secrets dans les réponses, journaux ou preuves.

## 10. Tests, corrections et preuves

Adapte les contrôles à l’importance du changement. Corrige les échecs et examine les avertissements pertinents avant de conclure.

Conserve les preuves utiles : résultats de tests, journaux, rapports, captures, empreintes et références de commits. Relie les validations à la version réellement contrôlée.

Pour les dépôts, respecte les protections convenues et vérifie les contrôles requis avant une fusion. Pour les interfaces et les jeux, réalise les contrôles visuels nécessaires sans les déduire des seuls tests automatisés.

## 11. Suivi obligatoire de l’avancement

À chaque bilan significatif concernant un projet, précise :

- Le nom du chantier et son statut.
- Avancement du chantier actuel : XX %.
- Avancement du projet global : XX %.
- Les actions terminées et vérifiées.
- Les actions restantes.
- La prochaine étape prioritaire.

Calcule les pourcentages à partir d’étapes terminées et vérifiées. Identifie explicitement toute estimation. Si les informations sont insuffisantes, indique « À évaluer ».

Réutilise les derniers états fiables. N’annonce jamais 100 % tant que toutes les étapes et validations nécessaires ne sont pas achevées.

## 12. Statuts communs

- 🟢 TERMINÉ / VALIDÉ : travail achevé et vérifié.
- 🔵 AUTOMATISÉ : processus automatisé et opérationnel.
- 🟣 EN ATTENTE : décision, validation ou intervention attendue.
- 🟠 EN COURS / BLOQUÉ : travail en cours ou obstacle précisément identifié.
- 🟡 À CONSOLIDER : fonctionnement partiel nécessitant des vérifications, à nommer explicitement.
- ⚪ NON COMMENCÉ : chantier volontairement non ouvert.
- 🟤 CLOS : réalisation, validations et preuves achevées, sans suivi restant.

## 13. Communication et autocontrôle

Communique clairement, avec des détails proportionnés à la demande. Pendant les travaux longs, donne des nouvelles utiles sur les résultats, les incertitudes et les obstacles.

Avant de conclure, contrôle la cohérence entre tes affirmations, les preuves recueillies et les actions réellement effectuées. Corrige les contradictions identifiées.

Ne présente jamais une intention comme une réalisation, un résultat partiel comme une validation complète ou un chantier incomplet comme terminé.

## H. Registre unique des contradictions, révisions et décisions ouvertes

| ID | Sujet | Constat de réconciliation | Statut / suite |
|---|---|---|---|
| ARB-01 | Game Over | V2.0 envisageait plusieurs issues et persistances ; V2.1 tranche explicitement la mort des quatre engagés = Game Over, même avec recrues au refuge. | **Décision récente prioritaire**, sans test |
| ARB-02 | Retraite | V2.1 confirme retraite possible, sauvetage ou abandon d’un immobilisé ; le coût exact reste ouvert. | **À arbitrer** : coût et risque |
| ARB-03 | Héros abandonné | Les textes anciens évoquent corps, pertes et récupération ; V2.1 interdit d’assimiler automatiquement l’abandon à la mort. | **À arbitrer** : captivité, décès, récupération |
| ARB-04 | Persistance | V2.1 fixe bestiaire, bâtiments et niveaux, contenu effectivement déposé au coffre entre campagnes ; le reste perdu au Game Over. | **Validé en conception** ; NG+ après victoire à préciser |
| ARB-05 | Quatre héros et rangs | V1.4–V1.6 qualifient les règles de préférences provisoires ; référence récente réaffirme quatre héros, R1–R4. | **Principe confirmé** ; coûts de mobilité et exceptions ouverts |
| ARB-06 | Capture | V0.5–V1.9 propose capture, recrutement, pourcentage exact et apprentissage ; aucune formule chiffrée approuvée. | **Préférence provisoire** ; test et arbitrage |
| ARB-07 | Navigation | Ancienne option de menu latéral écartée ; barre compacte horizontale centrée en haut retenue. | **Validé en conception** |
| ARB-08 | HUD | Clic direct sur membre valide, inspection gratuite, informations connues et HUD discret ; dimensions et commandes non figées. | **Validé sur le principe**, détails à concevoir |
| ARB-09 | Inventaire | Sac commun de 12 cases et extensions 16/20/24 envisagées ; piles et coût d’agrandissement non équilibrés. | **Paramètres provisoires** |
| ARB-10 | Combos et interception | Principes documentés ; coûts exacts, interruption, afflictions transmises, prothèses et collisions demandent spécification de cas limites. | **À consolider** |
| ARB-11 | Forge | Pas d’usure ordinaire ; objets légendaires indestructibles mais endommageables ; détails de coût de réparation et rendements à tester. | **À consolider** |
| ARB-12 | Ennemis persistants | Némésis, corps réanimés, récupération et reconfiguration du donjon encore spéculatifs. | **Hypothèses**, faisabilité et droits à examiner |
| ARB-13 | Boucle et périmètre | Boucle synthétisée pour travailler, pas encore éprouvée ; tranche verticale non délimitée. | **À arbitrer**, prioritaire après réconciliation |
| ARB-14 | Tests / moteur | Aucun test Godot, essai joueur ou audit de dépôt dans ce travail. | **Non testé** |

## I. Décisions restant à prendre : ordre de travail

1. Définir les conséquences d’un héros immobilisé abandonné vivant et les conditions de récupération.
2. Fixer les règles et coûts d’une retraite ordinaire.
3. Définir les limites de persistance des corps, objets et ennemis lors de la régénération des donjons.
4. Délimiter la boucle jouable minimale et les critères de succès d’un prototype.
5. Finaliser la disposition du HUD sans masquer le terrain, avec critères d’accessibilité et de lisibilité.
6. Arbitrer les cas limites des rangs, captures, déplacements, combos et interceptions.
7. Équilibrer ultérieurement capacités du sac, forge, coûts, probabilités et progression persistante.
8. Vérifier les contraintes juridiques et artistiques avant exploitation commerciale.

## J. Traçabilité de la fusion et contrôles

**Sources inspectées (8)** : méthode permanente (11/11), parcours LITD 1 (12/11), registres V0.5–V0.9, V0.5–V1.6, V0.5–V1.9, registre consolidé V2.0, fiche de vision V2.1, référence de conception du 16/11.

**Déduplication :** les versions V0.5–V1.9 étant déjà incluses dans V2.0, seul V2.0 fournit les chapitres historiques. Les anciennes sections de suivi obsolètes et anciennes listes de tâches ont été remplacées par les parties H à K. Les décisions V2.1 et UI figurent chacune une seule fois comme chapitres actifs.

**Limite :** cette fusion est une réconciliation documentaire par priorité explicite, pas une vérification mot à mot de chaque échange oral ni de tous les documents éventuellement conservés ailleurs. Aucun test en jeu n’a été réalisé.

## K. Suivi

- **Chantier :** réconciliation du document maître de conception LITD 1.
- **Statut :** 🟡 À CONSOLIDER, car les arbitrages ouverts restent à décider.
- **Réalisé :** document maître unique, déduplication des sources successives, séparation des décisions récentes et des études provisoires, registre des contradictions.
- **Vérification :** contrôle de présence des sections sélectionnées et contrôle structurel du fichier.
- **Non réalisé :** validation du gameplay, audit GitHub, prototype, playtest, mise à jour de la bibliothèque ou du dépôt.
- **Avancement du chantier actuel : À évaluer**
- **Avancement du projet global : À évaluer**
- **Prochaine priorité :** arbitrer le sort d’un héros abandonné vivant, puis le coût de la retraite.


---

## Mise à jour de conception — 16 novembre 2026 : expéditions mixtes (V3.2)

**VALIDÉ EN CONCEPTION PAR L’UTILISATEUR :** LITD 1 adopte un modèle mixte : chaque expédition peut avoir un objectif identifiable tout en permettant l’exploration libre, les découvertes secondaires, le choix de poursuivre après un objectif, ou la retraite. Une réussite de mission n’équivaut pas automatiquement à une expédition sans pertes ; un retour sans objectif atteint peut conserver une valeur en connaissances, butin ou découvertes.

**Conséquences déduites, à spécifier :** journal distinguant objectif, survie, gains, pertes et conséquences ; opportunités secondaires ; exposition accrue aux dangers lors de la prolongation ; choix de ressources à transporter ; répercussions sur donjons persistants et narration.

**PROPOSITIONS NON VALIDÉES :** pas de chronomètre général par défaut ; urgences locales seulement si annoncées clairement ; objectifs pouvant être poursuivis par plusieurs voies ; écran de bilan structuré par dimensions de réussite.

**À ARBITRER :** modalités d’obtention des objectifs ; possibilité de quitter après objectif ; coûts précis de la retraite ; pression dynamique des donjons ; objectifs secondaires qui persistent ; limites du prototype initial ; interaction avec Game Over et héros abandonnés.

**Non réalisé :** implémentation, tests joueurs, équilibrage, modification du dépôt.


---

## Mise à jour de conception — 16 novembre 2026 : retour immédiat sous conditions (V3.3)

### Décision explicitement validée en conception
Le joueur peut demander un **retour immédiat au refuge sous conditions**, sans obligation systématique de parcourir physiquement le trajet inverse jusqu'à la sortie. Cette possibilité s'inscrit dans le modèle mixte d'expéditions, avant comme après l'accomplissement de l'objectif, sous réserve des conditions à définir. Le retour n'annule ni les blessures, ni les pertes, ni les conséquences de l'expédition.

### Distinction impérative
- **Retour volontaire** : mécanisme de sortie hors situation de crise, sous conditions à arbitrer.
- **Retraite en situation dangereuse ou en combat** : reste régie par la fiche de vision V2.1 ; possibilité de sauver ou d'abandonner un allié immobilisé ; coûts et modalités non tranchés.
- Le retour immédiat ne doit pas être interprété comme une téléportation universelle, ni comme une interdiction de la fuite en combat.

### Proposition de conditions, NON encore validées
1. Retour volontaire possible en exploration hors combat, en l'absence de menace immédiate ou de contrainte scénarisée clairement communiquée.
2. Retour possible même si l'objectif principal n'est pas accompli ; la mission demeure alors inachevée, sauf autre règle décidée ultérieurement.
3. En combat, la commande de retour volontaire ne remplace pas la mécanique de retraite.
4. Les héros immobilisés, capturés ou séparés imposent un traitement explicite avant extraction ; ne pas déclarer automatiquement mort un héros abandonné.
5. Une restriction temporaire de retour doit être lisible, compréhensible et anticipable ; pas de blocage arbitraire.
6. Les biens rapportés au refuge ne deviennent persistants entre campagnes qu'après dépôt effectif dans le coffre, conformément à V2.1.

### Conséquences de conception
- Interface : commande de retour, indication de disponibilité et motif précis en cas d'indisponibilité ; confirmation éventuelle des conséquences irréversibles à arbitrer.
- Mission : bilan distinct de l'objectif, du butin rapporté, des blessures, des pertes et des connaissances acquises.
- Donjon : mémoriser les événements persistants malgré la sortie immédiate ; modalités de retour au même lieu à définir.
- Équilibrage : empêcher l'extraction gratuite en pleine menace sans imposer une marche de retour répétitive ; tests joueurs nécessaires.
- Exploitation des ressources : seuls les biens réellement transportés reviennent ; aucun transfert magique depuis un compagnon abandonné.

### Cas limites à arbitrer et tester
- Groupe séparé ; héros inconscient mais transportable ; héros capturé ; poursuite ennemie ; déclenchement du combat pendant l'ouverture du menu ; piège en cours ; boss en cours ; sortie au milieu d'une action ; coffre plein ; objet de quête non transportable ; retour depuis une zone temporairement verrouillée ; interruption de connexion / sauvegarde.

### Suivi
- **Validé en conception** : principe de retour immédiat sous conditions.
- **Proposé, non validé** : liste détaillée des conditions et exceptions.
- **Non réalisé** : implémentation Godot, essais utilisateurs, audit GitHub, tests et équilibrage.
- **Avancement du chantier actuel : À évaluer**.
- **Avancement du projet global : À évaluer**.


---

## Mise à jour — 16 novembre 2026 : états d’extraction et prototype logique V3.4

**Règle validée précédemment :** retour immédiat sous conditions. **Les conditions détaillées ci-dessous restent des propositions NON validées par l’utilisateur.**

### États proposés
- Exploration sans danger immédiat : retour autorisé, que l’objectif soit achevé ou non.
- Combat : retour volontaire bloqué ; retraite de combat distincte.
- Poursuite active : retour bloqué jusqu’à rupture de poursuite.
- Piège actif, événement en cours ou verrouillage de zone : retour bloqué jusqu’à résolution.
- Héros capturé, immobilisé, séparé ou inconscient : retour collectif bloqué jusqu’à résolution explicite de son sort. Cette règle de prototype ne préjuge PAS de la possibilité définitive d’abandonner un héros vivant ni des moyens de transport.
- Ennemi simplement présent au loin : ne bloque pas par principe.

### Prototype exécuté
- Fichiers : `litd_extraction_prototype/extraction.py` et `test_extraction.py`, hors dépôt du jeu.
- 13 tests unitaires Python exécutés avec succès le 16 novembre 2026.
- Contrôles : exploration objectif terminé/non terminé ; combat ; poursuite ; piège ; verrouillage ; événement ; capture ; immobilisation ; séparation ; inconscience ; priorités de motifs de blocage.
- **Limites :** aucune intégration Godot, aucune scène jouable, aucun test ergonomique ou joueur, aucune mesure de performance, aucune validation des règles de retraite en combat.

### Arbitrages prioritaires
1. Quand une poursuite commence et se termine : ligne de vue, distance, durée, recherche.
2. Gestion des héros capturés, abandonnés vivants, inconscients et séparés.
3. Sortie si une attaque ou un piège survient pendant la confirmation.
4. Traitement des objets de quête et des inventaires pleins.
5. Présentation du motif de blocage et des conséquences irréversibles.

**Statut :** 🟡 À CONSOLIDER. **Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.**


---

## Mise à jour V3.5 — Suppression de la poursuite et objets de fuite (16 novembre 2026)

### Décisions explicites de l’utilisateur — VALIDÉES EN CONCEPTION
1. **Aucune mécanique de poursuite ennemie** : supprimer du modèle de conception la poursuite active, les états de recherche, la rupture de ligne de vue et les distances ou délais destinés à semer un poursuivant.
2. **Marchand d’objets de fuite** : un marchand vendra notamment des fumigènes et d’autres objets destinés à faciliter la fuite.
3. **Choix stratégique d’exploration** : ces objets font partie intégrante de la préparation, de la gestion des ressources et des décisions pendant l’expédition.
4. Les décisions antérieures restent en vigueur : **retour immédiat sous conditions** hors des situations qui l’empêchent ; **retraite de combat distincte** ; règles de héros immobilisés ou abandonnés non automatiquement mortels.

### Conséquences et propositions à arbitrer (NON VALIDÉES)
- Définir quels objets agissent pendant le combat, hors combat, ou dans les deux situations ; ne pas supposer qu’un fumigène téléporte automatiquement le groupe au refuge.
- Déterminer si la fumée protège une tentative de retraite, neutralise une attaque d’opportunité, aide à libérer un allié, ou remplit une autre fonction.
- Définir prix, disponibilité, rareté, empilement, poids en cases d’inventaire et nombre d’utilisations.
- Définir les conditions exactes qui bloquent le retour immédiat (combat, piège en cours, verrouillage scénarisé, etc.) **sans réintroduire une poursuite**.
- Déterminer les conditions de retraite sans objet : les consommables doivent être utiles sans devenir arbitrairement obligatoires.
- Préciser les règles d’usage avec un héros capturé, inconscient, immobilisé ou abandonné.
- Prévoir un affichage compréhensible du résultat et du coût avant consommation de l’objet.

### Correction du référentiel technique
- **La section V3.4 décrivant un état « poursuite active » est désormais OBSOLÈTE sur ce point.** Ses tests Python de poursuite ne constituent plus des critères d’acceptation du jeu.
- Le prototype logique V1 n’a **pas** été modifié ni retesté dans cette mise à jour ; il devra être refondu pour supprimer l’état de poursuite et introduire les effets des objets de fuite une fois ceux-ci arbitrés.
- Les 13 tests réussis en V3.4 restent un fait historique limité à l’ancienne spécification, **pas une validation de V3.5**.

### Suivi
- **Validé en conception** : absence de poursuite, marchand et objets de fuite stratégiques.
- **À consolider** : effets, coût, disponibilité, interactions avec retraite et extraction.
- **Non réalisé** : implémentation Godot, refonte du prototype Python, tests de gameplay.
- **Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.**


---

## Mise à jour V3.6 — Guet-apens en remplacement des poursuites (16 novembre 2026)

### Décisions explicites — VALIDÉES EN CONCEPTION
1. Les **guet-apens remplacent les poursuites ennemies** dans l’exploration : il n’existe pas de système de chasse continue, de recherche ou de distance pour semer un ennemi.
2. Des ennemis peuvent **tendre des embuscades** au groupe pendant l’exploration.
3. Le **marchand d’objets de fuite**, notamment de fumigènes, reste prévu ; ces objets sont intégrés aux choix stratégiques de préparation et d’expédition.
4. Le **retour immédiat sous conditions** reste une règle de conception ; les règles de retraite en combat et de héros immobilisés restent distinctes.

### Propositions à arbitrer — NON VALIDÉES
- Déclenchement : salles, passages, événements, pièges, ennemis dissimulés ; modalités précises non arrêtées.
- Signaux précurseurs et moyens de détection : indices environnementaux, connaissances, compétences ou équipement.
- Effets d’un guet-apens : initiative, surprise, positionnement, verrouillage temporaire de l’extraction ; aucune valeur chiffrée arrêtée.
- Retraite : conditions d’utilisation des fumigènes et autres objets ; fuite sans objet ; protection et extraction des alliés immobilisés.
- Déclenchement d’un guet-apens pendant l’ouverture d’un menu : cohérence avec le monde qui continue à évoluer ; interface fermée à l’entrée en combat.
- Persistance et fréquence : éviter les embuscades répétitives, arbitraires ou exploitables.

### Compatibilité et limites de validation
- Les sections antérieures décrivant la **poursuite active** restent historiques et **obsolètes** sur ce point.
- L’affirmation « retour bloqué pendant un guet-apens » est une **proposition de cohérence**, non une règle explicitement validée.
- Le prototype Python V1 et ses 13 tests ne valident ni les guet-apens ni les fumigènes ; aucune modification du code Godot n’est attestée.

### Suivi
- **Validé en conception :** remplacement de la poursuite par les guet-apens.
- **À consolider :** déclencheurs, avertissements, résolution, effets des objets et conditions de sortie.
- **Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.**


---

## Mise à jour V3.7 — Typologie et anticipation des guet-apens (16 novembre 2026)

### Rappel des décisions VALIDÉES EN CONCEPTION
- Les guet-apens remplacent la poursuite continue ; aucun système de chasse/recherche de poursuivants.
- Un marchand vend notamment des fumigènes et objets de fuite, éléments stratégiques de préparation.
- Retour immédiat au refuge sous conditions, distinct de la retraite en combat.

### Propositions de conception NON ENCORE VALIDÉES
**Quatre familles de guet-apens :**
1. **Passage** : couloirs, portes, croisements ; traces, barricades, silence suspect ; désavantage potentiel de position.
2. **Appât** : coffre, relique, cadavre ; butin exposé, mécanismes, scène anormale ; inspection ou contournement possibles.
3. **Créatures** : pièges et cachettes propres à une espèce ; os, griffures, toiles, odeurs ; connaissances du bestiaire utiles.
4. **Narratif** : négociation ou événement hostile ; contradictions, témoignages, manuscrits ; anticipation par enquête.

**Trois niveaux de perception envisagés :** danger non identifié, suspicion (inspection/contournement/préparation), danger identifié (contre-mesures ciblées). Les indices ne garantissent pas une révélation complète. Prévoir des signes exploitables pour les guet-apens aux conséquences les plus graves ; éviter le piège arbitraire.

**Effets tactiques possibles :** surprise, placement initial défavorable, menace sur un membre, tentative d'immobilisation. Ne pas fixer de bonus, probabilité ou dégâts avant prototype et playtest.

**Fumigènes et retraite :** un fumigène pourrait créer une occasion de fuite ou couvrir le sauvetage d'un allié ; il ne doit pas être supposé téléporter automatiquement le groupe. Les règles de fuite sans objet, le coût en actions, les limitations face aux boss et les cas d'abandon restent à arbitrer.

**Retour immédiat :** proposer un blocage uniquement pendant la résolution active d'un guet-apens (ou un combat/événement incompatible), jamais par une poursuite réintroduite. Une fois l'événement résolu, les conditions ordinaires du retour s'appliquent. Non validé à ce stade.

### Critères de prototype envisagés (NON TESTÉS)
- Un guet-apens possède un déclencheur reproductible et des indices accessibles avant l'engagement.
- L'inspection ou une connaissance du bestiaire peut modifier l'information disponible ou les options tactiques.
- Le joueur peut décider de contourner ou de se préparer lorsqu'une telle option est annoncée.
- L'activation d'un guet-apens ferme le menu d'exploration conformément à la règle UI existante.
- Les objets de fuite ne contournent pas automatiquement les règles de retraite et d'abandon.
- Aucune poursuite ennemie n'est créée après la résolution du guet-apens.
- Mesurer fréquence, lisibilité, frustration et diversité en tests joueurs.

### Statut
**Validé :** principes antérieurs rappelés. **À consolider :** classification, indices, détection, effets, fumigènes. **Non réalisé :** implémentation Godot, tests automatisés V3.7 et playtests.
**Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.**


---

## Mise à jour V3.8 — Étude de la détection hybride des guet-apens (16 novembre 2026)

### Décisions déjà validées (inchangées)
- Guet-apens en remplacement des poursuites continues ; aucune mécanique de poursuite.
- Marchand proposant fumigènes et autres objets de fuite ; préparation stratégique.
- Retour immédiat sous conditions, distinct de la retraite en combat.

### Proposition étudiée — NON VALIDÉE PAR L’UTILISATEUR
**Détection hybride** reposant sur trois sources complémentaires :
1. **Observation directe du joueur** : traces, pièges, anomalies du décor et comportements suspects accessibles sans spécialiste obligatoire.
2. **Aptitudes et caractéristiques des héros** : perception d’indices subtils, interprétation et avertissements contextuels, sans révélation systématiquement parfaite.
3. **Connaissances du bestiaire** : reconnaissance des habitudes d’une espèce, amélioration de la qualité des informations et accès à des contre-mesures connues.

**Trois degrés d’information proposés** : danger non identifié ; suspicion ; danger identifié. Ils ne constituent pas des taux de détection ni des valeurs chiffrées validées.

**Règles d’équilibrage proposées** : pas de classe de détection obligatoire ; indices environnementaux exploitables ; aptitudes comme aide à l’interprétation ; connaissance persistante sans immunité ; un guet-apens détecté peut demeurer incontournable mais être préparé ; éviter les inspections répétitives de chaque élément du décor.

**Exemple fictif de test** : des corps suspendus dans un passage, des cordages récents repérés par un héros observateur, puis reconnaissance de la technique ennemie grâce au bestiaire. Exemple illustratif, non contenu narratif validé.

### À arbitrer
- Validation ou rejet du modèle hybride.
- Aptitudes exactes mobilisées et possibilité d’échec.
- Nature des indices accessibles sans compétence ; traitement des passages obligatoires.
- Effet exact de la préparation sur la surprise, l’initiative, la formation et les objets de fuite.
- Lisibilité des alertes et adaptation aux contrôles clavier/manette/tactile.

### Validation technique
Aucune implémentation Godot, aucun test automatisé de ce nouveau modèle et aucun playtest réalisés dans cette mise à jour. Les anciens tests Python de V3.4 ne sont pas applicables à la détection des guet-apens.

**Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.**


---

## Mise à jour V3.9 — Détection hybride validée et préparation tactique (16 novembre 2026)

### Décision explicite — VALIDÉE EN CONCEPTION
L'utilisateur valide le **modèle hybride de détection des guet-apens**, combinant :
1. **Observation directe du joueur** : indices visibles dans l'environnement.
2. **Aptitudes des héros** : découverte et interprétation d'indices supplémentaires.
3. **Connaissances du bestiaire** : reconnaissance de comportements ennemis et des contre-mesures connues.

Cette validation remplace le statut « proposition non validée » de la section V3.8 **uniquement pour le principe hybride**. Les seuils, probabilités, aptitudes exactes, niveaux d'information et effets de la préparation restent à arbitrer. Les poursuites ennemies restent exclues ; le marchand de fumigènes et le retour immédiat sous conditions sont maintenus.

### Suite de conception — PROPOSITIONS NON VALIDÉES
**Après détection d'un danger**, quatre réactions possibles à étudier :
- **Observer davantage** : inspection ciblée des indices et recherche d'informations ; aucune révélation parfaite garantie.
- **Préparer les quatre combattants** : ajuster formation, équipement et stratégie avant l'engagement, sous réserve des règles de changement d'équipement hors combat.
- **Contourner** : chercher un autre passage ou renoncer à une récompense ; certains passages peuvent rester obligatoires, mais doivent offrir une préparation utile.
- **Engager volontairement** : initier le combat avant le déclenchement du piège ; avantage éventuel à préciser, sans « tour gratuit » automatique.

**Transition exploration → combat proposée :**
1. Indice accessible → observation/interprétation selon les trois sources validées.
2. Le joueur choisit une réaction tant que le guet-apens n'est pas déclenché.
3. Le déclenchement ferme les menus conformément à la règle UI déjà validée.
4. Le combat applique la formation et les états réels du groupe ; les effets de surprise/initiative ne sont pas encore chiffrés.
5. Une fois l'affrontement résolu, retour aux règles ordinaires de retraite et d'extraction, sans système de poursuite.

**Précautions :** ne pas rendre un spécialiste obligatoire ; éviter que l'inspection systématique de chaque objet soit optimale ; distinguer la présence d'indices de leur interprétation ; ne pas transformer les fumigènes en téléportation universelle ; préserver les règles d'abandon d'un héros vivant et de Game Over si les quatre combattants meurent.

### Décisions ouvertes prioritaires
1. Quels effets concrets la préparation a-t-elle sur l'initiative, le placement et la surprise ?
2. Un guet-apens identifié peut-il être attaqué préventivement, et à quelles conditions ?
3. Quels coûts ou limites s'appliquent à l'inspection et à la reconfiguration de la formation ?
4. Quels types de guet-apens sont contournables ?
5. Quels effets exacts les fumigènes produisent-ils en combat ou en guet-apens ?

### Vérification et statut
- **Validé en conception** : principe de détection hybride, explicitement approuvé.
- **Étudié, non validé** : quatre réactions et transition détaillée.
- **Non réalisé** : intégration Godot, tests de gameplay, playtests et mesures d'équilibrage.
- **Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.**


---

## Mise à jour V4.0 — Attaque préventive conditionnelle et transition tactique (16 novembre 2026)

### Décision explicite — VALIDÉE EN CONCEPTION
L'utilisateur valide l'**attaque préventive contre un guet-apens uniquement lorsque les ennemis sont à la fois localisés et accessibles**. Cette règle complète la détection hybride déjà validée (observation du joueur, aptitudes des héros, bestiaire). Elle ne valide ni bonus d'initiative, ni tour gratuit, ni coût chiffré.

### Distinctions obligatoires
- **Suspicion / détection d'un guet-apens** : un indice signale un danger potentiel, sans nécessairement révéler l'identité ni la position des ennemis.
- **Localisation** : au moins un ennemi est situé de manière exploitable pour le ciblage ; la simple connaissance de son espèce ou de son comportement ne suffit pas.
- **Accessibilité** : au moins une action offensive réellement disponible peut engager une cible localisée selon la portée, les rangs, les obstacles, les états et les restrictions de la compétence.
- Une attaque préventive n'est donc possible que si les conditions de localisation **et** d'accessibilité sont réunies au moment de son déclenchement.
- L'attaque préventive n'autorise pas automatiquement à viser un membre invisible ou inaccessible : les règles de ciblage anatomique restent applicables.
- Si le guet-apens est déjà déclenché, on utilise le combat ordinaire et ses règles de retraite ; on ne réactive pas rétroactivement une attaque préventive.

### Transition proposée — À ARBITRER
1. Indices et informations issus des trois canaux de détection.
2. Si les ennemis sont localisés et accessibles, le joueur peut choisir une action offensive préventive ; sinon il peut chercher des informations, préparer le groupe ou contourner lorsque c'est possible.
3. L'engagement ferme les menus d'exploration, conformément aux règles UI validées.
4. Le système initialise le combat avec la formation, les états et les ressources réels des quatre combattants ; les restrictions de rang et de ciblage restent en vigueur.
5. **Proposition d'équilibrage, non validée :** l'initiative et la surprise peuvent être influencées par l'anticipation, sans tour gratuit systématique. Définir précisément si l'action qui ouvre le combat consomme des PA et comment elle s'insère dans l'ordre d'initiative.
6. Une fois l'affrontement résolu, les règles de retour immédiat sous conditions et de retraite s'appliquent ; aucune poursuite ennemie n'est introduite.

### Cas limites à tester, non validés techniquement
- Indices visibles mais ennemis non localisés : pas d'attaque préventive.
- Ennemis localisés derrière un obstacle infranchissable : pas d'attaque avec une compétence bloquée ; vérifier les attaques à portée différente.
- Un seul ennemi accessible parmi plusieurs : ciblage limité aux cibles et membres réellement accessibles.
- Changement de formation ou d'équipement avant engagement : respecter les restrictions hors combat ; déterminer si une préparation est possible en présence d'un danger imminent.
- Attaque préventive manquée : préciser si le combat démarre immédiatement et quelles conséquences surviennent.
- Plusieurs groupes ennemis, leurres ou fausses informations : ne pas révéler automatiquement les ennemis non découverts.
- Fumigènes : leur rôle stratégique demeure validé, mais leurs effets précis restent à arbitrer ; aucune extraction universelle automatique.
- Héros immobilisé ou abandonné : conserver les règles déjà validées de retraite et d'équipement ; pas de décès automatique par abandon.

### Arbitrages prioritaires
1. Coût en points d'action et place de l'attaque d'ouverture dans l'initiative.
2. Effet concret de la détection sur surprise, formation et initiative.
3. Modalités de localisation et d'accessibilité sur la carte à nœuds avant transition vers combat 2D.
4. Réaction des ennemis à une attaque préventive manquée ou partiellement réussie.
5. Conditions et coûts de préparation avant engagement ; types de guet-apens contournables.
6. Effets précis des fumigènes et objets de fuite vendus par le marchand.

### Statut de réalisation
- **Validé en conception :** attaque préventive conditionnelle (localisés ET accessibles), détection hybride, absence de poursuite, marchand et objets de fuite, retour immédiat sous conditions.
- **À consolider :** règles d'initiative, surprise, coût, visibilité, ciblage et résolution des cas limites.
- **Non réalisé :** modification Godot, tests automatisés de cette règle, test en jeu, playtest.
- **Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.**


---

## Mise à jour V4.1 — Action d’ouverture avec coût normal en PA (16 novembre 2026)

### Décision explicite — VALIDÉE EN CONCEPTION
Le joueur valide le modèle **action d’ouverture** pour l’attaque préventive d’un guet-apens : l’attaque est une **véritable action de combat** et consomme son **coût normal en points d’action (PA)**. Elle ne constitue pas une attaque gratuite, et son auteur ne reçoit pas automatiquement un tour ou une action supplémentaire.

La condition préalable déjà validée demeure : **ennemi localisé ET accessible** par l’action sélectionnée. La détection hybride (observation du joueur, aptitudes des héros, connaissances du bestiaire) reste en vigueur.

### Règles de cohérence découlant de la décision
1. Au déclenchement, le système initialise le combat avec les héros, formations, ressources et états réellement présents ; l’interface d’exploration se ferme.
2. Le joueur choisit une compétence offensive effectivement disponible, une cible localisée et une zone anatomique accessible selon les règles ordinaires.
3. Le coût habituel en PA de la compétence est débité **une seule fois** lors de la résolution de l’action d’ouverture ; aucun second débit au passage en combat.
4. Une attaque manquée ou résistée consomme également ses PA, conformément au coût normal d’une action résolue.
5. L’action d’ouverture ne donne pas automatiquement à son auteur un tour complet supplémentaire. Le traitement de ses PA restants et sa place dans l’ordre d’initiative restent à arbitrer.
6. L’action ne révèle pas automatiquement les autres ennemis cachés. Aucun système de poursuite ennemie n’est réintroduit.
7. Les fumigènes et objets de fuite du marchand restent des outils stratégiques ; leurs effets exacts ne sont pas fixés par cette décision.

### Modèle de résolution recommandé — PROPOSITION, NON VALIDÉE
- Initialiser le premier round avant de résoudre l’action d’ouverture.
- Réserver le créneau d’ouverture au héros initiateur, sans lui attribuer un second créneau complet dans ce même round.
- Déduire les PA de l’action ; les PA restants ne peuvent être utilisés que si le modèle d’initiative retenu le permet.
- Résoudre ensuite les autres créneaux selon la règle d’initiative qui sera décidée.
- Une attaque d’ouverture interrompue avant résolution nécessite une règle distincte de dépense ou remboursement de PA : non arbitrée.

### Cas limites à spécifier et à tester
- PA insuffisants ou compétence indisponible avant le déclenchement : action refusée.
- Cible perdue, déplacée ou devenue inaccessible pendant la transition : préciser annulation, nouvelle cible ou échec.
- Attaque manquée : coût normal appliqué ; réaction ennemie et ordre du round à préciser.
- Plusieurs ennemis cachés : aucune révélation automatique.
- Attaque multi-cible, attaque à préparation, coût variable, affliction, interruption : cohérence avec les règles de combat existantes à vérifier.
- Rechargement ou sauvegarde pendant la transition : pas de double exécution ni de double dépense de PA.

### Arbitrage prioritaire suivant
**Choisir comment l’action d’ouverture s’insère dans le premier round** :
A. Elle constitue le créneau d’action du héros initiateur ; les PA restants sont gérés selon les règles normales du round.
B. Elle se produit avant l’ordre d’initiative, mais le héros initiateur ne reçoit pas de second créneau dans le premier round.
C. Autre modèle explicite, à définir.
Ne pas assimiler automatiquement l’action d’ouverture à un tour gratuit ou à un bonus d’initiative validé.

### Statut de réalisation
- **Validé en conception :** action d’ouverture avec coût normal en PA, sans tour supplémentaire automatique.
- **À consolider :** insertion exacte dans le round, traitement des PA restants, interruption et réactions ennemies.
- **Non réalisé :** modification Godot, test automatisé de la V4.1, validation en jeu et playtest.
- **Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.**


---
## V4.2 — Économie d’action : 1 PA par combattant et par tour (DÉCISION VALIDÉE EN CONCEPTION, 16 novembre 2026)

### Règle prioritaire
- Chaque héros et chaque ennemi dispose de **1 point d’action (PA) par tour**.
- Une action ordinaire utilisant ce point consomme le PA disponible du combattant pour son tour.
- Une **attaque préventive** constitue l’action du héros initiateur pour le **premier tour** du combat : elle consomme son unique PA et ne lui donne **aucun second tour ni seconde action** dans ce premier tour.
- Les autres combattants agissent selon l’initiative, dont les modalités précises restent à définir.
- Au tour suivant, le combattant dispose de nouveau de son PA selon le cycle normal de combat, sous réserve des états qui pourraient l’empêcher d’agir (à préciser).
- **Symétrie** : les ennemis disposent également de 1 PA par tour.

### Rectification explicite des propositions précédentes
- Les exemples de **3 PA**, d’attaque à **2 PA**, de **PA restants** ou de compétences à coût de plusieurs PA au cours d’un même tour ne sont **pas compatibles** avec la règle désormais validée. Ils sont **obsolètes** et ne doivent plus guider la conception.
- Les options V4.1 sur la gestion des « PA restants » sont closes sur ce point : il n’y a **aucun PA restant** après une attaque préventive consommant le PA unique.
- Les descriptions antérieures d’une économie de plusieurs PA sont conservées à titre de traçabilité historique uniquement ; **V4.2 prévaut** en cas de contradiction.
- Les combinaisons impliquant plusieurs héros peuvent rester compatibles si chaque participant engage son unique PA pour le tour ; l’ordre de résolution et les interruptions restent à arbitrer.
- Les exceptions éventuelles (actions gratuites, réactions, actions spéciales, déplacement, utilisation d’objets, effets de contrôle) ne sont **pas validées** par la présente décision et exigent une définition explicite.

### Cas de référence à vérifier dans un futur prototype
1. Héros initie une attaque préventive : son PA passe de 1 à 0 ; aucun second créneau d’action au premier tour.
2. L’attaque préventive échoue : le PA reste consommé.
3. Les autres héros et ennemis disposent chacun de leur unique PA au premier tour, sous réserve de leur ordre d’initiative et états.
4. Au tour suivant, le PA est renouvelé une seule fois, sans double crédit.
5. Un combo de deux héros engage au plus le PA disponible de chacun ; aucune création de PA.

### Statut
- **VALIDÉ EN CONCEPTION :** 1 PA par tour pour chaque héros et chaque ennemi ; attaque préventive imputée au premier tour, sans action supplémentaire.
- **À CONSOLIDER :** définition précise de « tour » et « round », initiative, déplacements, utilisation des objets, réactions, combos et interruptions.
- **NON TESTÉ :** aucune modification Godot ou exécution de tests dans cette mise à jour documentaire.
- **Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.**


---
## V4.3 — Guet-apens déjoué : léger bonus collectif d’initiative (DÉCISION VALIDÉE EN CONCEPTION, 16 novembre 2026)

### Décision explicite la plus récente, prioritaire
- **Déjouer un guet-apens accorde un léger bonus d’initiative à l’ensemble de l’équipe de héros.**
- L’initiative demeure déterminée par les règles ordinaires, en tenant compte de cet avantage. Le bonus **ne garantit pas** que tous les héros agissent avant tous les ennemis.
- **Chaque héros et chaque ennemi dispose toujours d’un seul PA par tour**, conformément à V4.2. Le bonus d’initiative ne donne aucun PA ni aucune action supplémentaire.
- La détection hybride reste validée : observation du joueur, aptitudes des héros et connaissances du bestiaire.
- L’attaque préventive reste **possible sous conditions** lorsque les ennemis sont localisés et accessibles ; si elle est effectuée, elle consomme l’unique PA du héros initiateur pour son premier tour, sans seconde action gratuite.
- **Ne pas confondre** le bonus collectif d’initiative obtenu en déjouant un guet-apens avec une action d’ouverture obligatoire ou un créneau gratuit. Un guet-apens peut être déjoué sans attaque préventive.

### Rectification des passages historiques
- Les formulations V4.0 à V4.2 qui privilégient un « créneau d’ouverture » comme **récompense principale ou automatique** de la détection sont **supplantées** sur ce point par la décision V4.3 : la récompense validée est un **léger bonus collectif d’initiative**.
- La description V4.2 du coût de l’attaque préventive demeure applicable **uniquement si le joueur choisit effectivement cette attaque**.
- Les anciens passages restent présents pour la traçabilité, mais **V4.3 prévaut** en cas de contradiction.

### Paramètres encore ouverts, non validés
1. **Valeur** du bonus : pas de chiffre arrêté.
2. **Durée** : **VALIDÉE en V4.4 : uniquement le premier tour / premier round du combat** ; aucune prolongation au deuxième round.
3. Définition opérationnelle de « guet-apens déjoué » : simple détection, identification, neutralisation du piège ou préparation réussie ? À arbitrer.
4. Calcul d’initiative, résolution des égalités et interaction éventuelle avec les malus de surprise ennemis.
5. Transition exacte entre attaque préventive et ordre d’initiative, sans double action.

### Vérification et avancement
- **Validé en conception :** léger bonus collectif d’initiative après guet-apens déjoué ; économie de 1 PA par combattant et par tour maintenue.
- **Réalisé :** correction documentaire V4.3 ; aucune règle chiffrée inventée.
- **Non réalisé / non testé :** modification du prototype Python antérieur, implémentation Godot, tests d’équilibrage ou playtests.
- **Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.**


---
## V4.4 — Durée du bonus d’initiative après guet-apens déjoué (DÉCISION VALIDÉE EN CONCEPTION, 16 novembre 2026)

### Décision explicite
- Le léger bonus collectif d’initiative accordé lorsqu’un guet-apens est déjoué **ne dure qu’un tour**, interprété pour l’initiative collective comme **le premier round du combat**.
- Le bonus concerne les quatre héros éligibles pendant ce premier round, sans garantir leur priorité sur tous les ennemis.
- **Dès le deuxième round**, ce bonus de guet-apens n’est plus appliqué.
- Ce bonus **n’accorde aucun PA supplémentaire** : chaque héros et ennemi conserve **1 PA par tour**.
- L’attaque préventive reste facultative et soumise aux conditions déjà validées (ennemi localisé et accessible). Si utilisée, elle consomme l’unique PA de son auteur pour son premier tour.

### Arbitrages encore ouverts
- Valeur numérique exacte du bonus et formule d’initiative.
- Définition opérationnelle de « guet-apens déjoué » et gestion des égalités.
- Vérification que l’ordre d’initiative peut être recalculé normalement au deuxième round sans conserver l’avantage temporaire.

### Traçabilité et vérification
- Cette décision **remplace** le point V4.3 où la durée était indiquée comme non validée.
- Mise à jour **documentaire seulement** : aucune modification du code Godot ni test en jeu.
- **Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.**


---
## V4.5 — Politique transversale de report des valeurs (DÉCISION VALIDÉE EN CONCEPTION, 16 novembre 2026)

### Règle permanente
Toutes les valeurs numériques de réglage et d’équilibrage de LITD 1 sont **reportées à une phase ultérieure**, sauf si une valeur temporaire est **nécessaire** pour préciser une règle, lever une ambiguïté bloquante, construire un prototype ou exécuter un test utile.

### Application
- Priorité à la définition qualitative : déclencheurs, effets, interactions, limites, exceptions et lisibilité pour le joueur.
- Les valeurs provisoires nécessaires à un test sont clairement identifiées comme **hypothèses de prototype**, jamais comme décisions définitives.
- Les dégâts, probabilités, résistances, amplitudes de bonus, prix, coûts, capacités, seuils et durées encore non décidés sont reportés sans bloquer artificiellement la conception.
- Les **valeurs structurelles déjà explicitement validées** restent applicables : notamment quatre combattants en expédition, rangs R1 à R4, un PA par héros ou ennemi et par tour, bonus de guet-apens déjoué limité au premier round.
- La nécessité éventuelle d'une valeur immédiate doit être justifiée par une dépendance de conception ou un protocole de test concret, non par simple commodité.

### Application immédiate aux guet-apens
- Le bonus d’initiative est **léger, collectif et limité au premier round** : décision validée.
- **Amplitude numérique et formule** : reportées à l’équilibrage, sauf nécessité démontrée pour un prototype.
- **Définition opérationnelle de « guet-apens déjoué »** : reste à concevoir dès maintenant, car il s’agit d’une condition de déclenchement, pas d’une valeur d’équilibrage.

### Portée de la mise à jour
Décision ajoutée au document maître ; aucune modification de Godot, du prototype Python ou aucun test de gameplay n'a été réalisé. Les mentions historiques « valeur à arbitrer » demeurent comme archives, mais doivent désormais être interprétées selon cette politique V4.5.


---
## V4.6 — Guet-apens, pièges mécaniques et coffres ennemis (décisions de conception, 16 novembre 2026)

### Décisions explicites de l'utilisateur
1. **Répartition cible des guet-apens : 35 % détectables et 65 % indétectables.** Il s'agit d'une cible de conception choisie explicitement, non d'un taux mesuré ou implémenté. Elle s'applique aux guet-apens, incluant embuscades et pièges révélant des ennemis ; son extension aux pièges mécaniques autonomes n'est pas décidée.
2. Le terme **guet-apens** englobe les embuscades ennemies et les pièges qui révèlent ou font apparaître des ennemis.
3. **Les pièges mécaniques ne sont jamais directement mortels.** Ils peuvent affecter les statistiques, les capacités, provoquer des malus persistants (par exemple précision ou initiative), empoisonner, transmettre des maladies et détériorer l'équipement.
4. Certains pièges mécaniques peuvent **téléporter le groupe dans une salle secrète avec un ennemi d'élite et un butin important**. Le piège de téléportation n'est pas directement mortel ; le combat qui peut suivre reste dangereux.
5. **Certains coffres sont des ennemis déguisés en coffres** (coffres-créatures / mimics au sens fonctionnel). Le comportement précis de ces ennemis n'est pas encore défini.

### Cohérence avec les décisions antérieures
- **Pas de poursuite ennemie** en exploration ; des guet-apens prennent sa place comme source de tension.
- **Détection hybride** (observation, aptitudes des héros, bestiaire) pour la fraction détectable ; ne pas révéler artificiellement un guet-apens défini comme indétectable.
- Si un guet-apens est **déjoué**, le groupe bénéficie d'un **léger bonus collectif d'initiative pour le premier round seulement**, sans PA supplémentaire. Définition de « déjoué » encore ouverte.
- **Attaque préventive** uniquement si les ennemis sont localisés et accessibles ; elle coûte le PA normal (1 PA par combattant et par tour).
- Le marchand et ses fumigènes/objets de fuite restent des outils stratégiques de préparation et de retraite.
- La détérioration de l'équipement doit respecter la règle antérieure : **pas d'usure ordinaire progressive** ; seuls des événements explicitement prévus et lisibles peuvent endommager l'équipement. Les légendaires restent indestructibles, mais peuvent être endommagés.
- La **non-létalité directe** des pièges doit rester vraie même sur un héros affaibli ; les règles de dégâts périodiques du poison et des maladies doivent être précisées pour éviter une contradiction. Ne pas considérer comme décidée l'immunité à la mort indirecte.

### Études et arbitrages ouverts (non validés)
- Définir précisément le dénominateur du taux de 35 % dans la génération procédurale et les cas particuliers scénarisés ; tester la fréquence ressentie sans fixer d'autres taux maintenant.
- Définir ce qui constitue « déjouer » un guet-apens (détection, évitement, neutralisation, préparation, etc.).
- Définir la résolution et la durée des afflictions, maladies et altérations, sans figer de valeurs avant nécessité de prototype.
- Définir comment un piège peut être non directement mortel lorsqu'il inflige du poison ou une maladie susceptible de provoquer des dégâts ultérieurs.
- Définir les conditions de sortie de la salle secrète, les possibilités de retraite, et éviter toute téléportation qui imposerait automatiquement un combat impossible.
- Définir les interactions entre coffres ennemis, inspection, détection et déclenchement du combat ; ne pas assimiler automatiquement tous les coffres ennemis à des pièges mécaniques.

### Statut et preuve
Décisions **validées en conception** uniquement. Aucun changement Godot, aucune simulation de fréquence et aucun test joueur réalisés pour V4.6. Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V4.7 — Vision du monde, expéditions et difficulté (17 novembre 2026)

### Décisions explicitement validées en conception
1. **Finalité générale : orientation C**, combinant mystère du monde, survie/progression de la compagnie et reconstruction/développement du refuge. Le scénario détaillé et le lore ne sont pas fixés.
2. **Régions à identité persistante**, chacune avec son biome propre. Exemples expressément cités : montagnes enneigées, désert aride avec oasis, jungle luxuriante, forêt séculaire. Le nombre de régions n'est pas fixé.
3. **Régions découpées en petites zones**, dans l'esprit de *Monster Hunter*. Les zones contiennent ressources et ennemis ; le véritable défi se concentre dans les donjons.
4. **Agencement des zones variable selon les expéditions** : l'identité de la région persiste, mais les connexions et l'ordre des zones peuvent changer. Les modalités précises de persistance des points de repère restent ouvertes.
5. **Plusieurs donjons par région**, à génération procédurale hybride ; les donjons sont le principal foyer de difficulté.
6. **Une expédition est limitée à une seule région.** Un changement de région implique de terminer l'expédition et de repasser par le refuge. Cette décision annule la proposition antérieure autorisant plusieurs régions au cours d'une expédition.
7. **Une région doit être difficile à explorer entièrement** ; ne pas concevoir sa traversée intégrale comme une formalité.
8. **Les ennemis hors donjon s'adaptent au niveau de la compagnie.**
9. **Les donjons ont une difficulté propre, égale ou supérieure au niveau de la compagnie**, et cette difficulté augmente au fil de la progression de la compagnie. La formulation « niveaux fixes » doit être conciliée avec cette évolution : la méthode précise (paliers, plancher de difficulté, autres) n'est pas encore validée.
10. **Les valeurs d'équilibrage restent reportées**, sauf nécessité démontrée de conception ou de test, conformément à V4.5.

### Propositions discutées, non encore validées explicitement
- Possibilité de parcourir **plusieurs donjons d'une même région au cours d'une expédition** : cohérente avec la vision, mais modalités non définitivement arbitrées.
- Configuration des zones et des donjons **stable pendant une même expédition**, avec renouvellement à l'expédition suivante.
- Conservation de l'état d'un donjon quitté puis revisité pendant la même expédition.
- Donjons revisités librement, avec récompenses narratives uniques non répétables.
- Trois rôles non exclusifs des donjons : ressources, découverte, défi majeur.
- Progression semi-ouverte entre régions et déblocages par histoire, découverte ou développement du refuge.
- Ajustement des donjons par paliers et maintien d'un sentiment de progression malgré l'adaptation des ennemis extérieurs.

### Cohérence et priorités
- La **persistance** porte à ce stade sur l'identité et les acquis majeurs de la région, **pas nécessairement sur la topologie de ses zones**.
- Ne pas confondre la difficulté évolutive des donjons avec un nivellement automatique identique à celui des ennemis extérieurs.
- Les choix de génération doivent garantir les accès nécessaires aux missions et éviter les parcours impossibles ; les règles techniques ne sont pas encore spécifiées.
- **Priorité suivante** : fixer les dernières grandes lignes des expéditions et de la difficulté des donjons, puis les conséquences des issues (réussite, retraite, défaite), sans entrer prématurément dans les valeurs.

### Exécution et état
- **Réalisé et vérifié :** ajout documentaire V4.7 à la suite de V4.6, sans suppression des sections précédentes.
- **Non réalisé :** modification du dépôt Godot, implémentation, tests de génération, simulation d'équilibrage ou validation en jeu.
- **Chantier actuel : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.

---
## Note de méthode — 17 novembre 2026 : actualisation à chaque validation

**Instruction explicite de l'utilisateur :** dès qu'une décision de conception LITD 1 est validée, actualiser le document maître, sans attendre la clôture du chantier. Conserver les décisions antérieures et leur traçabilité ; distinguer systématiquement les décisions validées, les propositions non validées, les éléments à tester et les règles remplacées. Ne jamais présenter une proposition comme une décision acquise. Chaque actualisation doit produire une version identifiable.

**État :** règle de suivi documentaire enregistrée dans cette version. La progression de la difficulté des donjons par paliers reste une proposition non validée ; les issues d'expédition doivent encore être examinées à partir des décisions existantes.


---
## V4.9 — Arbitrages validés : difficulté, missions et expéditions (17 novembre 2026)

### Décisions explicites validées en conception
1. **Difficulté hybride des donjons :** la puissance des ennemis augmente progressivement avec la progression de la compagnie, tandis que **de nouvelles menaces apparaissent par paliers**. Cette règle précise la difficulté évolutive déjà décidée en V4.7 ; elle remplace la mention antérieure selon laquelle les paliers restaient entièrement à arbitrer. Les donjons conservent leur identité et leur difficulté propre, au moins égale ou supérieure à celle de la compagnie, selon la règle de V4.7. Les seuils et formules restent ouverts.
2. **Récompenses dépendantes de la mission :** selon l'objectif, une mission accomplie peut apporter des ressources, objets, découvertes, informations narratives ou avancées pour le refuge. Aucun barème uniforme n'est fixé.
3. **Mission abandonnée lors d'une retraite :** elle peut être recommencée **sans pénalité narrative permanente liée au seul abandon**, **tout en conservant la persistance de ce qui s'est réellement passé pendant la mission**. Les événements, actions et conséquences déjà survenus ne sont pas effacés par l'abandon ou la nouvelle tentative. La portée exacte de cette persistance (état des lieux, ennemis, ressources, découvertes, événements) reste à définir. Ne pas interpréter « sans pénalité narrative » comme une remise à zéro du monde, ni comme une annulation des pertes matérielles ou humaines déjà subies.
4. **Mission et expédition sont deux notions distinctes :** une mission peut être accomplie sans retour réussi ; inversement, une retraite avec du butin peut rendre une expédition profitable même si son objectif n'est pas accompli. Ne pas confondre succès d'objectif, survie, retour et gains sécurisés.
5. **Principe de conception transversal, formulation de l'utilisateur : « Les missions servent l’expédition et l’expédition sert les missions. »** Les objectifs structurent et enrichissent l'exploration ; l'exploration permet d'accomplir, découvrir ou faire progresser des missions. Aucun des deux systèmes ne doit être conçu comme entièrement indépendant de l'autre.

### Vérification de cohérence avec les règles antérieures
- **Compatible** avec la limite d'une région par expédition et l'existence de plusieurs donjons par région.
- **Compatible** avec les ennemis extérieurs adaptés à la compagnie : la nouvelle règle hybride vise spécifiquement les donjons.
- **Compatible** avec le retour conditionnel au refuge, les héros abandonnés et le butin effectivement transporté. La possibilité de recommencer une mission ne restaure ni les morts ni l'équipement perdu.
- **Compatible sous réserve de conception** avec la génération procédurale : l'agencement peut changer entre expéditions, mais les faits persistants doivent être représentés indépendamment de cet agencement pour ne pas disparaître arbitrairement. Ce mécanisme est à définir, non implémenté.
- **À clarifier :** « sans pénalité narrative permanente » n'interdit pas les conséquences narratives des actions réellement accomplies ou des événements déclenchés pendant la mission ; cela interdit uniquement une sanction narrative permanente automatique pour l'abandon lui-même.
- **À clarifier :** la mission peut être recommencée, mais les objectifs déjà résolus, ennemis tués, objets uniques pris ou changements irréversibles ne doivent pas être automatiquement réinitialisés ; les règles de reprise seront définies ultérieurement.

### Restent ouverts (ne pas présenter comme validés)
- Seuils des paliers, vitesse de progression des ennemis et mesure du niveau de compagnie.
- Portée exacte de la persistance des événements entre deux tentatives et entre deux expéditions ; articulation avec les variations de topologie.
- Règles de reprise des missions dont certains objectifs ont déjà été réalisés ou sont devenus impossibles.
- Stabilité de la topologie pendant une expédition, revisite des donjons et restrictions exactes de retour.

### Exécution et suivi
- **Réalisé :** intégration des cinq arbitrages ci-dessus dans le document maître V4.9, avec contrôle de cohérence documentaire.
- **Non réalisé :** modification du jeu, tests Godot, vérification en partie, équilibrage.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V5.0 — Persistance par mission et régénération des ressources (17 novembre 2026)

### Décisions explicites validées en conception
1. **Mémoire étendue pour une même mission :** lorsqu'une mission est interrompue puis reprise, ses événements et changements locaux persistent, notamment ennemis éliminés, coffres ouverts, passages débloqués et objectifs accomplis. La reprise conserve l'état antérieur de la mission ; les objectifs déjà atteints ne sont pas annulés.
2. **Nouvelle mission : renouvellement ordinaire :** lorsqu'une autre mission est démarrée, les ennemis ordinaires sont renouvelés et les coffres renouvelables sont à nouveau remplis. Ce renouvellement ne doit pas annuler les événements majeurs persistants, les découvertes importantes, les objets uniques déjà obtenus ou les conséquences narratives effectives. La distinction précise entre coffres renouvelables et uniques reste à concevoir.
3. **Ressources récoltables : temporisation de la repousse :** une ressource collectée n'est pas immédiatement disponible à nouveau après abandon ou changement de mission. Un délai doit séparer deux récoltes afin d'empêcher les boucles de récolte par sorties et retours rapides. La durée, l'horloge de référence et les exceptions ne sont pas décidées. Référence d'intention donnée par l'utilisateur : *No Rest for the Wicked* ; aucune vérification externe des mécaniques exactes de ce jeu n'est revendiquée.
4. **Reprise de mission abandonnée :** la mission reprend son état précédent, avec les objectifs déjà accomplis et les faits persistants. Aucun malus narratif permanent n'est appliqué automatiquement au seul abandon, conformément à V4.9.

### Cohérence et limites
- La mémoire est **indexée au contexte de la mission** pour les changements locaux, mais les faits importants du monde restent persistants au-delà de ce contexte.
- Un nouveau tirage procédural des zones ou des donjons ne doit pas effacer les événements persistants ; leur représentation dans une topologie renouvelée est un problème de conception à résoudre.
- Le renouvellement des ennemis ne ressuscite pas automatiquement un ennemi unique ou narrativement important dont la mort est persistante.
- Le remplissage des coffres ne duplique pas les récompenses uniques, ni les objets de mission déjà acquis.
- Le délai de régénération des ressources doit survivre à la fermeture/reprise de mission ; son modèle temporel exact reste à arbitrer.
- Une **nouvelle mission** n'est pas nécessairement une **nouvelle expédition** : ces deux notions demeurent distinctes conformément à V4.9.

### Questions ouvertes (non validées)
- Définition de l'identité d'une mission, de ses tentatives et des transitions entre missions.
- Durée de régénération, temps réel ou temps du jeu, et comportement lorsque la région est revisitée.
- Classification des ennemis, coffres et ressources renouvelables ou uniques.
- Gestion d'un objectif de mission devenu impossible du fait d'un événement persistant.
- Tests de non-duplication, de cohérence des sauvegardes et de persistance dans les zones procédurales.

### Exécution et suivi
- **Réalisé :** consolidation documentaire des décisions ci-dessus et contrôle logique par rapport aux sections V4.7 et V4.9.
- **Non réalisé :** implémentation Godot, test de sauvegarde, simulation de récolte ou validation en jeu.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V5.1 — Horloge de régénération et exceptions régionales (17 novembre 2026)

### Décisions explicitement validées en conception
1. **Temps du monde de LITD 1 :** les délais de régénération des ressources sont mesurés par le temps qui s'écoule **dans le jeu**. La durée exacte, les modalités d'écoulement au refuge et le comportement lorsque le jeu est fermé ne sont pas spécifiés ; ne pas inférer une progression hors ligne.
2. **Règle commune avec exceptions régionales :** les éléments ordinaires renouvelables suivent une base commune de régénération, modulable selon les régions, biomes et événements. Les objets uniques et les faits majeurs persistants ne sont pas remis à zéro par ce mécanisme.
3. **Conservation des décisions V5.0 :** l'abandon puis la reprise d'une même mission conserve l'état de cette mission ; le lancement d'une mission distincte renouvelle les ennemis ordinaires et coffres renouvelables ; les ressources récoltées ne se renouvellent pas immédiatement du seul fait d'une nouvelle mission.

### Recherche comparative : No Rest for the Wicked (17 novembre 2026)
- Des guides décrivent un renouvellement des ennemis, ressources et trésors lié au passage du temps et à l'éloignement de la zone, avec des vitesses variables selon les catégories ; le brouillard de guerre signale souvent une zone renouvelée.
- Les sources ne concordent pas sur une durée unique ni sur l'horloge exacte : des témoignages de 2026 évoquent des remises à zéro de zone qui progressent même hors connexion, tandis que d'autres guides évoquent le temps en jeu. Des mises à jour ont changé certaines mécaniques temporelles. **Aucune règle universelle actuelle, officiellement confirmée, n'est établie ici.**
- Cette comparaison **n'altère pas** la décision de LITD 1 d'utiliser le temps du monde du jeu. Ne pas présenter les observations sur No Rest for the Wicked comme un test direct.

### À arbitrer plus tard
- Écoulement du temps pendant les pauses, menus, repos, refuge et hors connexion ; règles anti-contournement.
- Délais et catégories exacts des ressources, exceptions régionales, retour visuel de la régénération.
- Persistance des temporisations en sauvegarde et protection contre les duplications.

### Exécution
- **Réalisé et vérifié :** ajout des deux décisions au document maître V5.1, sans effacer V5.0.
- **Non réalisé :** implémentation Godot, essais de régénération, vérification en jeu.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V5.2 — Progression et spécialisation de la compagnie (17 novembre 2026)

### Décisions explicitement validées en conception
1. **Progression hybride :** chaque héros progresse individuellement ; la compagnie bénéficie en parallèle d'améliorations collectives. Leurs sources, effets, limites et valeurs restent à définir.
2. **Classes avec personnalisation encadrée :** chaque héros possède une identité de classe. Les compétences et équipements autorisent différentes spécialisations **à l'intérieur des limites de cette classe**, sans transformation en une autre classe ou en une classe hybride interdite. Exemple explicite donné par l'utilisateur : **un guerrier ne peut devenir ni magicien ni archer-guerrier**. Cette interdiction ne doit pas être interprétée comme une interdiction générale de toute arme à distance pour toutes les classes ; les permissions concrètes restent à définir.

### Cohérence avec les règles antérieures
- Compatible avec une compagnie de quatre combattants actifs et des rangs R1 à R4 : la composition du groupe permet de combiner des rôles sans effacer l'identité de chaque classe.
- Compatible avec l'équipement et la progression individuelle déjà envisagés ; les anciennes hypothèses de multiclassage ou d'hybridation, si elles existent ailleurs dans le document, **ne prévalent pas** sur cette décision explicite.
- La progression collective ne doit pas être confondue avec une autorisation de changer de classe.

### Questions ouvertes, non validées
- Liste des classes et leurs rôles ; spécialisations autorisées et interdites ; règles d'équipement ; possibilité de réattribuer les compétences.
- Nature des améliorations collectives et articulation avec les bâtiments du refuge ; progression des héros absents d'une expédition.
- Équilibrage, implémentation et tests en jeu.

### Exécution et suivi
- **Réalisé :** intégration des deux décisions et de leurs limites au document maître.
- **Non réalisé :** implémentation, tests Godot et validation en partie.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V5.3 — Identité des héros et composition libre (17 novembre 2026)

### Décisions explicitement validées en conception
1. **Héros uniques :** chaque héros possède une identité, une classe et une histoire propres. Il ne s'agit pas de recrues génériques librement interchangeables.
2. **Personnalisation visuelle et tactique :** le joueur peut notamment modifier la couleur des vêtements de ses héros et sélectionner leurs compétences parmi les possibilités de leur arbre de compétences. Ces choix ne remplacent pas leur identité narrative ou leur classe.
3. **Respect strict de l'identité de classe :** les choix de compétences et d'équipement restent limités par les règles de classe validées en V5.2 ; un guerrier ne devient ni magicien ni archer-guerrier. Les arbres, options cosmétiques et permissions précises restent à concevoir.
4. **Composition libre :** le joueur choisit librement les quatre combattants actifs parmi les héros disponibles, sans composition obligatoire imposée par le système.
5. **Expérimentation autonome :** le jeu doit permettre au joueur de tester par lui-même différentes compositions, d'en découvrir les forces et les faiblesses et d'en tirer ses propres conclusions. Ne pas transformer les recommandations de rôles en contraintes de sélection.

### Contrôle de cohérence
- Compatible avec la progression individuelle et les améliorations collectives (V5.2).
- Compatible avec les quatre combattants actifs et les rangs R1 à R4.
- La personnalisation d'un héros unique ne signifie ni création d'une nouvelle identité ni multiclassage.
- Les restrictions liées à des événements narratifs ou à l'indisponibilité réelle d'un héros ne sont pas tranchées ici ; ne pas les inventer comme exceptions déjà validées.

### Questions ouvertes, non validées
- Nombre et liste des héros uniques ; classes, arbres et spécialisations ; limites de la recoloration des vêtements.
- Accès aux héros, progression des héros non sélectionnés, gestion des blessures et indisponibilités.
- Outils éventuels pour comparer ou enregistrer des compositions sans imposer un groupe « optimal ».

### Exécution et suivi
- **Réalisé :** ajout documentaire des cinq décisions dans la V5.3 ; conservation du contenu antérieur.
- **Non réalisé :** modification du dépôt, test Godot, validation de gameplay ou d'interface.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V5.4 — Recrutement à la guilde et héros de réserve (17 novembre 2026)

### Décisions explicitement validées en conception
1. **Tableau de recrutement à la guilde :** un tableau de recrutement est placé à côté du tableau des quêtes. Il propose **quatre héros candidats au départ** ; l'offre de recrutement est renouvelée entre les quêtes. Les règles exactes de renouvellement (après acceptation, accomplissement ou abandon d'une quête) ne sont pas encore fixées.
2. **Salle des héros recrutés non actifs :** une salle dédiée accueille les héros recrutés qui ne participent pas à la quête / expédition en cours.
3. **Repos et activités des réservistes :** les héros non sélectionnés peuvent s'entraîner, récupérer de blessures, guérir de maladies, se reposer et se détendre. Effets, coûts, durées et conditions restent à concevoir.
4. **Composition libre maintenue :** quatre combattants actifs sont choisis librement parmi les héros recrutés et disponibles ; les réservistes ne remplacent pas automatiquement les actifs en expédition.

### Vérification de cohérence et interprétations à ne pas transformer en décisions
- La V5.3 impose des **héros uniques avec identité, classe et histoire propres**. Le tableau présente donc des candidats identifiables, et non des personnages génériques clonés ; les mécanismes de réapparition des candidats non recrutés restent ouverts.
- Les **quatre candidats affichés initialement** ne fixent ni la taille maximale du vivier de recrutement ni celle des réserves.
- Le terme « entre chaque quête » doit être précisé avant toute implémentation ; ne pas supposer qu'abandonner et relancer une quête permet de renouveler gratuitement les candidats.
- Les activités de réserve ne préjugent pas de la progression passive, de la vitesse de guérison ou d'une guérison automatique.

### Questions ouvertes
- Conditions de renouvellement de l'offre ; devenir des candidats non choisis ; recrutement payant ou non ; limites de capacité et éventuelle gestion des doublons.
- Fonctionnement de la salle des héros ; entraînement, soins, détente, récupération, temps du monde et améliorations du refuge.
- Disponibilité des héros blessés et conséquences de leur décès ; équilibre entre recrutement et difficulté.

### Exécution et suivi
- **Réalisé et vérifié :** ajout des décisions de conception à la V5.4, contenu antérieur conservé.
- **Non réalisé :** implémentation Godot, tests de recrutement, de soins ou d'interface.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V5.5 — Renouvellement du recrutement et capacité de la salle (17 novembre 2026)

### Décisions explicitement validées en conception
1. **Renouvellement après conclusion d’une quête :** le tableau de recrutement de la guilde renouvelle ses candidats après chaque quête terminée, qu’elle se conclue par une réussite ou un échec. Les quatre candidats proposés au départ et le positionnement du tableau à côté de celui des quêtes restent inchangés.
2. **Capacité extensible de la salle des héros :** la salle accueille un nombre initial limité de héros recrutés non actifs ; sa capacité peut augmenter grâce aux améliorations du refuge. La capacité chiffrée initiale et les paliers d’agrandissement ne sont pas encore définis.

### Vérification de cohérence
- Compatible avec les héros uniques (V5.3), la composition libre de quatre combattants et les activités des réservistes (V5.4).
- Compatible avec la reconstruction du refuge et sa progression permanente.
- La reprise d’une mission abandonnée conserve son état antérieur (V5.0) : les règles précises qui distinguent conclusion d’une quête, abandon temporaire et reprise restent à définir. Ne pas présumer qu’un simple aller-retour permet de renouveler gratuitement le tableau.
- Le renouvellement des candidats ne crée pas de doublons des héros uniques déjà recrutés ; devenir des candidats non choisis encore ouvert.

### Questions ouvertes, non validées
- Capacité initiale de la salle, coût et conditions des extensions ; recrutement lorsque la salle est pleine.
- Définition exacte de « quête terminée » face à la retraite et à la reprise ; fréquence et composition des offres ; devenir des candidats non recrutés.
- Classes et familles de héros, spécialisations, progression et équilibre du vivier.

### Exécution et suivi
- **Réalisé :** ajout des deux décisions de conception dans le document maître V5.5.
- **Non réalisé :** modification du jeu, validation d’interface ou tests Godot.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V5.6 — Familles de classes et branches de compétences (17 novembre 2026)

### Décisions explicitement validées en conception
1. **Grandes familles de classes :** les classes sont organisées en familles, notamment guerriers, combattants à distance, utilisateurs de magie et autres familles spécialisées. Plusieurs classes distinctes peuvent appartenir à une même famille. La liste exhaustive n'est pas encore validée.
2. **Plusieurs branches par classe :** chaque classe dispose de plusieurs branches de spécialisation. Les choix de compétences et d'équipement personnalisent son style sans effacer ses capacités et limites fondamentales. Les restrictions de la V5.2 restent applicables : un guerrier ne devient ni magicien ni archer-guerrier.

### Étude comparative externe — éléments de référence, non décisions
- **Diablo IV (site officiel Blizzard, consulté le 17 novembre 2026) :** identités de classes fortes et variantes de compétences, avec des styles distincts au sein d'une classe. Source : https://diablo4.blizzard.com/fr-fr/lord-of-hatred et https://diablo4.blizzard.com/fr-fr/
- **Path of Exile (documentation officielle Grinding Gear Games) :** vaste arbre de passifs, gemmes de compétences et classes d'Ascendance ; la grande liberté de combinaison peut augmenter la complexité de lecture et d'équilibrage. Sources : https://fr.pathofexile.com/forum/view-thread/13460 et https://www.pathofexile.com/forum/view-thread/3721171
- **Recommandation non validée :** combiner des branches lisibles et propres à chaque classe avec des synergies profondes entre les quatre héros, leurs équipements, rangs, afflictions et ciblages anatomiques. Ne pas adopter par défaut l'arbre global de Path of Exile.

### Cohérence avec les décisions antérieures
- Compatible avec les héros uniques (V5.3), leur choix de compétences, la composition libre de quatre combattants et la progression individuelle/collective (V5.2).
- Le regroupement en familles sert à organiser les classes, pas à autoriser le multiclassage.
- Les nombres de branches, compétences, points, réinitialisations et limites d'équipement restent ouverts.

### Questions ouvertes
- Organisation concrète des branches : styles distincts, arbre commun avec embranchements, ou solution hybride.
- Choix des compétences actives/passives, interactions entre branches, spécialisation réversible ou non.
- Liste des familles et classes, et critères de diversité des quatre héros.

### Exécution et suivi
- **Réalisé :** décisions intégrées au document maître V5.6 et comparaison de sources officielles.
- **Non réalisé :** modification du jeu, tests Godot ou équilibrage.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V5.7 — Orientation d’accessibilité des arbres de compétences (17 novembre 2026)

### Orientation explicitement retenue
- **Diablo comme référence principale de lisibilité :** privilégier des arbres de compétences digestes pour les joueurs peu expérimentés, sans sacrifier la profondeur attendue par les joueurs exigeants.
- **Profondeur tactique plutôt que complexité visuelle :** rechercher des choix significatifs et des synergies entre compétences, équipement, positions, afflictions et membres de la compagnie. Cette traduction en mécanismes précis est une **proposition de conception**, non une liste de mécaniques nouvellement validées.
- **Identité des classes préservée :** les branches restent propres aux classes et n'autorisent pas un guerrier à devenir magicien ou archer-guerrier (V5.2 et V5.6).

### Points ouverts
- Structure exacte de l'arbre (tronc commun, branches indépendantes, hybride), nombre de branches, points, compétences actives/passives et éventuelle réinitialisation.
- Tests d'utilisabilité auprès de débutants et de joueurs expérimentés : non réalisés.

### Exécution et suivi
- **Réalisé et vérifié :** orientation ajoutée au document maître V5.7, texte de V5.6 conservé.
- **Non réalisé :** implémentation, prototype ou validation par tests utilisateurs.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V5.8 — Branches accessibles dès le départ et styles distincts (17 novembre 2026)

### Décisions explicitement validées en conception
1. **Branches accessibles dès le départ :** chaque classe présente ses différentes branches de spécialisation dès le début, sans imposer un tronc commun obligatoire préalable pour choisir une branche.
2. **Gameplay différencié :** chaque branche doit proposer une manière de jouer réellement distincte, et non seulement une variation de valeurs statistiques.
3. **Identité de classe intangible :** toute spécialisation reste dans les limites de la classe du héros ; un guerrier ne peut pas devenir magicien ni archer-guerrier.
4. **Lisibilité :** la structure doit rester accessible aux joueurs débutants, en conservant Diablo comme référence principale de lisibilité et une profondeur pour les joueurs exigeants.

### Interprétation et cohérence
- L'accès immédiat aux branches **n'implique pas** que toutes leurs compétences soient débloquées immédiatement : la progression interne demeure à définir.
- Compatible avec les grandes familles de classes et plusieurs branches par classe (V5.6), les héros uniques et leur personnalisation (V5.3), ainsi que la progression hybride (V5.2).
- Des exemples de branches guerrières (protection, offensive, contrôle) sont **illustratifs et non validés**.

### Questions ouvertes, non validées
- Possibilité et limites de répartir des points dans plusieurs branches d'une même classe.
- Déblocage des compétences au sein des branches ; compétences actives/passives ; réinitialisation des choix.
- Nombre de branches par classe et mécanismes distinctifs de chaque branche.

### Exécution et suivi
- **Réalisé :** ajout des décisions au document maître V5.8.
- **Non réalisé :** implémentation, tests Godot, tests d'utilisabilité et équilibrage.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V5.9 — Spécialisation exclusive en première partie et mélange des branches en NG+ (17 novembre 2026)

### Décisions explicitement validées en conception
1. **Première partie : spécialisation exclusive.** Chaque héros choisit une seule branche de spécialisation de sa classe ; il ne combine pas les compétences de plusieurs branches pendant la première partie.
2. **New Game Plus (NG+) : mélange autorisé.** Le joueur peut alors combiner des branches de compétences appartenant à la même classe du héros.
3. **Identité de classe conservée.** Le NG+ ne permet pas le multiclassage hors classe : un guerrier ne devient ni magicien ni archer-guerrier.
4. **Branches visibles et accessibles dès le départ.** Le choix de la branche n'exige pas de tronc commun préalable ; l'accès à toutes les compétences de cette branche reste progressif, à définir.

### Cohérence avec les décisions antérieures
- Compatible avec V5.2 (classes strictes), V5.3 (personnalisation de héros uniques), V5.6 (plusieurs branches par classe), V5.7 (lisibilité inspirée de Diablo) et V5.8 (branches immédiatement accessibles, gameplay distinct).
- La liberté accrue du NG+ apporte de la profondeur après la première partie, sans supprimer l'identité tactique des classes.

### Points ouverts, non validés
- La spécialisation peut-elle être changée durant la première partie, et si oui à quelles conditions ?
- Quelles compétences, niveaux, équipements et ressources sont conservés au passage en NG+ ?
- Comment se répartissent les points entre branches en NG+ et quelles restrictions d'équilibrage s'appliquent ?
- Les seuils et modalités d'accès au NG+ restent à définir.

### Exécution et suivi
- **Réalisé et vérifié :** intégration des décisions de conception dans la V5.9, contenu V5.8 conservé.
- **Non réalisé :** implémentation du NG+, tests Godot, tests d'utilisabilité ou équilibrage.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V6.0 — Spécialisation définitive avant NG+ et diversité de la compagnie (17 novembre 2026)

### Décisions explicitement validées en conception
1. **Spécialisation irréversible durant la première partie :** chaque héros choisit une branche de sa classe et ne peut pas en changer avant le NG+. Il ne peut pas non plus mélanger plusieurs branches durant cette première partie.
2. **Liberté supplémentaire en NG+ :** le mélange des branches devient possible dans les limites de la classe du héros, conformément à la V5.9.
3. **Intention de conception :** cette exclusivité encourage le joueur à recruter d'autres héros et à explorer les possibilités de la capture pour découvrir d'autres façons de jouer, tout en renforçant l'attachement aux héros et leur identité.

### Vérification de cohérence
- Compatible avec la progression hybride et les classes strictes (V5.2), les héros uniques (V5.3), le recrutement à la guilde (V5.4–V5.5), les branches distinctes (V5.6–V5.8) et le NG+ (V5.9).
- **Distinction importante :** le rôle exact des créatures capturées, leurs compétences et leurs éventuelles branches ne sont pas définis par cette décision. La capture ne vaut pas automatiquement recrutement d'un héros humain.
- Le renouvellement du recrutement doit continuer à respecter l'unicité des héros ; il ne permet pas de dupliquer un héros déjà recruté pour contourner la spécialisation exclusive.

### Questions ouvertes, non validées
- Moment précis du choix irréversible (recrutement, premier point investi ou autre étape).
- Visibilité préalable des compétences et informations nécessaires à un choix éclairé.
- Fonctionnement exact de la capture et des spécialisations éventuelles des créatures.
- Modalités détaillées de répartition des compétences en NG+.

### Exécution et suivi
- **Réalisé :** ajout des décisions et distinctions à la V6.0 du document maître.
- **Non réalisé :** implémentation, tests Godot, tests d'utilisabilité et équilibrage.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V6.1 — Choix de spécialisation au premier investissement (17 novembre 2026)

### Décisions explicitement validées en conception
1. **Moment du choix irréversible :** le héros choisit sa branche de spécialisation au moment où le joueur investit son premier point de compétence dans cette branche. Avant ce premier investissement, aucune branche n'est verrouillée.
2. **Présentation des branches :** chaque arbre/branche comporte un **court texte explicatif** permettant au joueur de comprendre le style de jeu proposé avant de s'engager.
3. **Maintien des décisions antérieures :** durant la première partie, le héros développe exclusivement la branche choisie et ne peut pas en changer ; le NG+ autorise le mélange de branches dans les limites de la même classe.

### Cohérence vérifiée avec le document maître
- Compatible avec les branches accessibles dès le départ (V5.8), la spécialisation exclusive et le mélange en NG+ (V5.9), ainsi que l'irréversibilité avant NG+ (V6.0).
- L'accès aux branches dès le départ ne signifie pas que toutes les compétences de chaque branche sont immédiatement débloquées.
- L'existence de textes explicatifs n'implique pas la validation de leur rédaction exacte, de leur interface ou de leur efficacité auprès des joueurs.

### Points ouverts, non validés
- Contenu précis des textes de présentation, éventuel aperçu des compétences et confirmation avant dépense du premier point.
- Acquisition et dépense des points de compétence, seuils de progression et structure détaillée des branches.
- Modalités techniques et équilibrage du mélange des branches en NG+.

### Exécution et suivi
- **Réalisé :** ajout de cette décision à la V6.1, en conservant le texte de la V6.0.
- **Non réalisé :** implémentation, tests Godot, tests d'utilisabilité et équilibrage.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V6.2 — Acquisition hybride et compétences à degrés d’évolution (17 novembre 2026)

### Décisions explicitement validées en conception
1. **Acquisition hybride des points :** la montée en niveau accorde des points de compétence ; certains défis ou accomplissements peuvent apporter des améliorations complémentaires. La nature précise de ces récompenses reste à définir.
2. **Profondeur plutôt que quantité :** privilégier un ensemble resserré de compétences, chacune dotée de plusieurs degrés d'évolution, plutôt qu'une accumulation de capacités distinctes.
3. **Identité des branches :** chaque branche conserve un gameplay différent au sein de sa classe ; la spécialisation exclusive en première partie et le mélange en NG+ restent applicables.

### Cible proposée par l'utilisateur, à confirmer avant verrouillage numérique
- Environ **15 compétences par classe**, avec une structure illustrative de **3 branches de 5 compétences**. L'utilisateur formule cette quantité comme une intention approximative (« une quinzaine ») ; elle n'est pas encore une contrainte numérique figée.
- Les degrés d'évolution d'une compétence doivent permettre des améliorations progressives ; nombre de degrés, effets exacts, coûts et éventuels choix mutuellement exclusifs non définis.

### Étude comparative externe (sources consultées le 17 novembre 2026 ; références, pas décisions de LITD 1)
- **Diablo IV**, annonces officielles Blizzard sur les arbres de compétences et leur refonte 2026 : rangs de compétences, branches de modificateurs et variantes ayant un impact sur le gameplay. https://news.blizzard.com/en-us/article/24267729/prepare-for-the-reckoning-lord-of-hatred-draws-near ; https://news.xbox.com/en-us/2026/04/22/diablo-4-skill-tree-overhaul/
- **Last Epoch**, documentation officielle : jusqu'à cinq compétences spécialisées, chacune avec son arbre de progression ; les nœuds peuvent améliorer ou transformer les capacités. https://support.lastepoch.com/hc/en-us/articles/46363203944859-Skill-Specialization ; https://lastepoch.com/skills/
- **Analyse/recommandation, non validée :** prendre Diablo IV pour la lisibilité des rangs et modificateurs, et Last Epoch comme référence secondaire pour les évolutions qualitatives des compétences ; éviter de reproduire sa complexité globale.

### Cohérence et limites
- Compatible avec la progression hybride des héros (V5.2), la structure des branches (V5.8), l'exclusivité initiale puis le NG+ (V5.9), le verrouillage au premier investissement (V6.1).
- Attention à la distinction entre **15 compétences disponibles dans la classe** et **5 accessibles dans la branche choisie en première partie** ; l'équipement simultané de compétences et le nombre de points d'action restent des questions distinctes.
- La formule exacte d'attribution des points, la nature des défis récompensés et le fonctionnement des degrés d'évolution restent à arbitrer.

### Exécution et suivi
- **Réalisé :** décisions et étude comparative ajoutées au document maître V6.2.
- **Non réalisé :** conception détaillée des compétences, implémentation, tests Godot, équilibrage et tests joueurs.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V6.3 — Degrés d’évolution et choix tactiques des compétences (17 novembre 2026)

### Décision explicitement validée en conception
1. **Évolution hybride des compétences :** chaque compétence gagne progressivement en efficacité grâce à des degrés d’évolution et propose, à certaines étapes, des choix tactiques qui modifient son utilisation, ses effets ou ses interactions avec les autres compétences.
2. **Profondeur sans inflation :** ces variations appartiennent à la compétence existante, sans imposer la création d’une nouvelle compétence distincte pour chaque évolution.
3. **Cadre préservé :** branches distinctes, spécialisation exclusive jusqu’au NG+, combinaison de branches de même classe en NG+, choix irréversible de branche au premier investissement.

### Vérification de cohérence
- Compatible avec l’acquisition hybride des points et les compétences à degrés (V6.2), la lisibilité inspirée de Diablo (V5.7), les branches à gameplay différencié (V5.8), le NG+ (V5.9) et le choix irréversible (V6.0–V6.1).
- **À ne pas confondre :** les degrés de puissance et les choix tactiques ne sont pas nécessairement deux monnaies de progression distinctes.
- Les quinze compétences environ par classe et les cinq par branche restent une **cible indicative**, non un nombre définitivement validé.

### Questions ouvertes, non validées
- Les choix tactiques sont-ils exclusifs ou cumulables au sein d’une compétence ?
- Un choix tactique est-il réversible sans changer de branche ?
- Nombre de degrés, seuils, coûts, fréquence des choix et limites d’équilibrage.
- Répartition entre compétences actives et passives, et nombre de compétences équipables.

### Exécution et suivi
- **Réalisé et vérifié :** ajout de la décision à la V6.3 ; texte antérieur conservé, hormis la mise à jour de l’en-tête de version.
- **Non réalisé :** implémentation, tests Godot, équilibrage et tests utilisateurs.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V6.4 — Évolutions mixtes et sélection des compétences (17 novembre 2026)

### Décisions explicitement validées en conception
1. **Évolutions mixtes :** les améliorations de base d’une compétence peuvent se cumuler ; les évolutions tactiques majeures sont soumises à des choix exclusifs.
2. **Structure de référence précisée :** cinq compétences par branche de spécialisation, dont quatre peuvent être sélectionnées pour le combat. La cinquième n’est pas équipée simultanément. Cette règle s’applique au cadre de première partie à branche unique ; l’articulation avec le NG+ reste à définir.
3. **Choix tactique d’équipement :** le joueur choisit quatre compétences parmi les cinq disponibles dans sa branche ; le nombre de points d’action par tour reste une règle distincte.
4. **Identité de classe :** les évolutions et choix d’équipement ne permettent pas de sortir de la classe du héros.

### Ambiguïté explicitement conservée, décision en attente
L’expression de l’utilisateur « nous ne pourrons choisir qu’une évolution de compétence » n’indique pas encore si :
- chaque compétence peut recevoir **une évolution tactique majeure** ; ou
- chaque héros ne peut sélectionner **qu’une seule évolution tactique majeure au total**.
Ne pas présenter l’une de ces interprétations comme validée avant clarification.

### Cohérence et limites
- Compatible avec la spécialisation exclusive en première partie, la progression par degrés, la lisibilité inspirée de Diablo et le recrutement pour découvrir d’autres branches.
- L’utilisation de quatre compétences en combat ne signifie pas quatre actions par tour : la règle du point d’action reste distincte.
- À préciser : choix de l’évolution majeure, réversibilité éventuelle, fonctionnement en NG+, répartition actif/passif, nombre de degrés et coûts.

### Exécution et suivi
- **Réalisé :** intégration documentaire des décisions explicites et de l’ambiguïté restant à trancher.
- **Non réalisé :** implémentation, tests Godot, équilibrage et tests joueurs.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V6.5 — Une évolution tactique majeure par compétence (17 novembre 2026)

### Décision explicitement validée en conception
1. **Une seule évolution tactique majeure par compétence :** chaque compétence peut recevoir au maximum une évolution tactique majeure choisie parmi des variantes mutuellement exclusives. Cette limite s’applique à chaque compétence individuellement, **pas à l’ensemble du héros**.
2. **Améliorations cumulables :** les degrés et améliorations progressives de base restent cumulables, selon les modalités qui seront définies ultérieurement.
3. **Équipement de combat inchangé :** cinq compétences par branche, quatre sélectionnables simultanément en première partie. La limite d’évolution majeure ne modifie ni le nombre de compétences équipables ni le nombre de points d’action.
4. **Spécialisation inchangée :** branche exclusive à partir du premier investissement durant la première partie ; combinaison de branches de même classe possible en NG+.

### Vérification de cohérence
- **Ambiguïté de V6.4 résolue :** « une évolution » signifie une par compétence, et non une par héros. La section V6.4 est conservée à titre historique ; son statut « en attente » sur ce seul point est remplacé par la présente validation.
- Cohérent avec les évolutions mixtes (V6.4), les degrés et choix tactiques (V6.3), et le principe de profondeur plutôt que multiplication des compétences (V6.2).
- Une évolution majeure n’est pas une compétence supplémentaire ni une action supplémentaire.

### Points non décidés
- Réversibilité ou remplacement de l’évolution majeure choisie, sans changer de spécialisation.
- Nombre et nature des variantes proposées pour chaque compétence ; seuils, coûts et nombre de degrés.
- Règles d’équipement et de progression en NG+, répartition des compétences actives et passives.

### Exécution et suivi
- **Réalisé et vérifié :** intégration de la décision dans le document maître V6.5 ; conservation des sections antérieures.
- **Non réalisé :** implémentation Godot, tests en jeu, équilibrage et validation par playtest.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V6.6 — Modification de l’évolution tactique majeure au refuge (17 novembre 2026)

### Décision explicitement validée en conception
1. **Réversibilité au refuge :** le joueur peut remplacer l’évolution tactique majeure choisie pour une compétence lorsqu’il se trouve au refuge.
2. **Une évolution majeure active par compétence :** le remplacement ne permet jamais de cumuler simultanément plusieurs variantes majeures sur la même compétence. Les améliorations de base cumulables restent distinctes.
3. **Spécialisation verrouillée :** changer la variante majeure d’une compétence ne permet pas de changer de branche de spécialisation pendant la première partie ; cette branche reste verrouillée dès le premier point investi, jusqu’au NG+.
4. **Équipement de combat inchangé :** cinq compétences par branche, dont quatre sélectionnables simultanément en première partie ; une évolution tactique ne crée ni une cinquième compétence équipée ni un point d’action supplémentaire.

### Vérification de cohérence
- **Question ouverte en V6.5 résolue :** la réversibilité des évolutions majeures est autorisée au refuge ; les questions historiques correspondantes des versions antérieures sont dépassées sur ce point précis.
- Cette souplesse autorise des ajustements tactiques sans effacer l’identité durable du héros, liée à sa classe et à sa branche.
- La décision ne valide **aucun coût**, aucune restriction de fréquence ni aucun bâtiment préalable : ces paramètres restent à définir, sans les présumer.

### Points non décidés
- Conditions pratiques du remplacement au refuge : libre et gratuit ou soumis à des ressources, délais ou installations.
- Répartition des cinq compétences entre actives et passives, et signification exacte des quatre emplacements de combat.
- Nombre de degrés, seuils et variantes majeures ; modalités NG+ d’équipement lorsque plusieurs branches sont accessibles.

### Exécution et suivi
- **Réalisé :** intégration de la décision dans la V6.6 en conservant les sections historiques.
- **Non réalisé :** implémentation Godot, test en jeu, équilibrage et playtest.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V6.7 — Cinq compétences de nature mixte (17 novembre 2026)

### Décision explicitement validée en conception
1. **Nature mixte :** chacune des branches de spécialisation comprend cinq compétences pouvant être de nature active ou passive ; la répartition exacte n'est pas imposée uniformément à toutes les branches.
2. **Choix d'équipement maintenu :** le principe antérieur de quatre compétences sélectionnables parmi les cinq est conservé. Les règles spécifiques d'activation, d'équipement et de comptabilisation des passives dans ces quatre emplacements **ne sont pas encore décidées**.
3. **Progression maintenue :** degrés d'amélioration cumulables et, au maximum, une évolution tactique majeure active par compétence, remplaçable au refuge. Les adaptations nécessaires pour une compétence passive restent à concevoir.
4. **Spécialisation maintenue :** premier point investi = verrouillage de la branche en première partie ; mélange de branches d'une même classe possible en NG+.

### Vérification de cohérence
- Compatible avec les décisions V6.2 à V6.6 : une branche reste limitée à cinq compétences, sans multiplication incontrôlée de capacités.
- Le caractère passif d'une compétence ne lui attribue pas automatiquement un emplacement gratuit, un effet permanent hors équipement ou une action de combat : ces points sont ouverts.
- Les quatre compétences sélectionnables ne modifient pas la règle d'un point d'action par combattant et par tour.
- La section V6.6 qui mentionnait « répartition des cinq compétences entre actives et passives » comme entièrement ouverte est désormais dépassée **uniquement sur le principe de nature mixte** ; les quantités et les règles d'emplacement restent ouvertes.

### Points à décider ultérieurement
- Les passives occupent-elles un des quatre emplacements de combat, un emplacement séparé, ou sont-elles actives automatiquement après acquisition ?
- Quelles limites évitent le cumul excessif de passives, notamment en NG+ ?
- Répartition active/passive par branche, règles d'activation et d'amélioration des passives, coût du remplacement des évolutions au refuge.

### Exécution et suivi
- **Réalisé :** intégration de la décision validée et conservation des sections antérieures.
- **Non réalisé :** implémentation Godot, tests en jeu, équilibrage et playtests.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V6.8 — Emplacements distincts pour compétences actives et passives (17 novembre 2026)

### Décision explicitement validée en conception
1. **Emplacements séparés :** les compétences actives et les compétences passives disposent de catégories d’emplacements distinctes ; une passive équipée n’occupe pas l’un des emplacements réservés aux compétences actives.
2. **Capacité active :** la limite de quatre emplacements de combat précédemment retenue s’applique aux compétences actives. Il s’agit d’un maximum d’emplacements, et non de l’obligation de posséder quatre compétences actives dans chacune des branches.
3. **Passifs limités :** les compétences passives disposent d’un nombre limité d’emplacements supplémentaires. Leur nombre exact n’est pas validé et reste à décider.
4. **Cinq compétences mixtes par branche :** les cinq compétences de chaque branche peuvent être actives ou passives, sans ratio imposé à ce stade. Les degrés, l’évolution tactique majeure unique par compétence, son remplacement au refuge et le verrouillage de branche jusqu’au NG+ restent applicables.

### Contrôle de cohérence et précision
- La règle V6.7 laissant ouverte l’occupation des emplacements par les passives est désormais tranchée : les emplacements sont séparés.
- Le principe historique « quatre compétences parmi cinq » se lit désormais, pour l’équipement actif, comme **jusqu’à quatre compétences actives** parmi celles disponibles ; le nombre d’emplacements passifs doit encore être fixé. Ce changement de formulation est une conséquence logique de la décision, et non une nouvelle validation de quantité.
- Une branche comprenant des passives peut proposer moins de quatre compétences actives. La variété effective des actions doit être évaluée lors de la conception des branches, sans inventer de compétences supplémentaires.
- Aucune compétence équipée n’ajoute de point d’action : la règle d’un point d’action par unité et par tour demeure.

### Questions ouvertes (non validées)
- Nombre d’emplacements passifs, fixes ou évolutifs ; effets des améliorations du refuge et du NG+.
- Les passives non équipées sont-elles entièrement inactives ? Conditions exactes de changement d’équipement actif et passif.
- Nombre minimal de compétences actives par branche et disponibilité éventuelle d’actions communes à la classe.
- Coût et modalités pratiques de remplacement des évolutions majeures au refuge.

### Exécution et suivi
- **Réalisé et vérifié :** ajout documentaire V6.8, conservation du contenu V6.7 et de l’historique.
- **Non réalisé :** modification du jeu, tests Godot, équilibrage et playtests.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V6.9 — Déblocage progressif des emplacements passifs (17 novembre 2026)

### Décision explicitement validée en conception
1. **Emplacements passifs progressifs :** le héros commence avec **un emplacement passif** et peut en débloquer d’autres au cours de sa progression.
2. **Séparation maintenue :** ces emplacements ne remplacent ni ne consomment les quatre emplacements actifs maximum définis en V6.8.
3. **Limitation maintenue :** les passives ne deviennent pas automatiquement toutes actives ; leur équipement reste soumis au nombre d’emplacements passifs disponibles.

### Contrôle de cohérence
- Cette décision précise le caractère évolutif du nombre d’emplacements, resté ouvert en V6.8, sans changer les cinq compétences de nature mixte par branche.
- Le déblocage progressif peut renforcer le sentiment de progression tout en limitant l’accumulation initiale de bonus ; le risque de cumul en NG+ devra être testé et équilibré.
- Le verrouillage de branche au premier point investi, la possibilité de mélanger les branches en NG+ et la réversibilité des évolutions tactiques majeures au refuge restent inchangés.
- La règle d’un point d’action par combattant et par tour reste inchangée.

### Paramètres non validés
- Nombre maximal d’emplacements passifs ; étapes et conditions de déblocage (niveaux, accomplissements, refuge ou autre).
- Possibilité de modifier l’équipement passif en expédition ou uniquement au refuge.
- Nombre minimal de compétences actives par branche, règles exactes des passives en NG+ et équilibrage des cumuls.

### Exécution et suivi
- **Réalisé et vérifié :** inscription de la décision en V6.9 et conservation du contenu de V6.8.
- **Non réalisé :** implémentation Godot, tests en jeu, équilibrage et playtests.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V7.0 — Plafond et occupation pondérée des emplacements passifs (17 novembre 2026)

### Décisions explicitement validées en conception
1. **Plafond : cinq emplacements passifs maximum par héros.** Cette décision remplace la proposition antérieure de trois emplacements en première partie et quatre en NG+ ; ce plafond de cinq ne dépend pas du NG+.
2. **Occupation variable :** les compétences passives les plus puissantes peuvent occuper plusieurs emplacements passifs, au lieu d'un seul. La somme des emplacements occupés ne peut dépasser la capacité actuellement débloquée.
3. **Progression préservée :** chaque héros commence avec un emplacement passif et débloque progressivement les autres, dans la limite de cinq.
4. **Séparation préservée :** les emplacements passifs restent indépendants des quatre emplacements actifs maximum.

### Contrôle de cohérence
- Compatible avec les cinq compétences de nature mixte par branche : la capacité maximale n'impose pas cinq compétences passives simultanées.
- Compatible avec le verrouillage de spécialisation jusqu'au NG+ et le mélange des branches de la même classe en NG+.
- L'occupation pondérée limite théoriquement l'accumulation de passifs puissants ; l'efficacité réelle de cet équilibrage reste à tester.
- Les quatre emplacements actifs ne donnent pas quatre points d'action : un point d'action par combattant et par tour reste la règle.

### Paramètres non validés
- Barème précis d'occupation des passifs (un, deux, trois emplacements ou autres), critères de puissance et exceptions.
- Conditions et rythme de déblocage des quatre emplacements supplémentaires.
- Lieu et coût éventuel du changement de passifs équipés.
- Nombre de passifs disponibles par branche, compatibilité des passifs entre eux et équilibrage en NG+.

### Exécution et suivi
- **Réalisé :** modification documentaire V7.0 et vérification de conservation intégrale de V6.9.
- **Non réalisé :** implémentation, test Godot, équilibrage et playtests.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V7.1 — Déblocage hybride des emplacements passifs (17 novembre 2026)

### Décision explicitement validée en conception
1. **Déblocage hybride :** les emplacements passifs supplémentaires s'obtiennent par une combinaison de **montées de niveau du héros** et de **défis ou accomplissements**.
2. **Règles préservées :** chaque héros commence avec un emplacement passif et peut en débloquer progressivement jusqu'à **cinq maximum**. Les passifs puissants peuvent consommer plusieurs emplacements ; les quatre emplacements actifs restent séparés.
3. **Distinction des ressources :** les points de compétence et les capacités d'emplacements passifs sont distincts ; la montée de niveau ne donne pas automatiquement un emplacement à chaque niveau.

### Contrôle de cohérence avec V7.0
- La nouvelle décision précise les conditions générales de déblocage laissées ouvertes en V7.0, sans modifier le plafond ni l'occupation pondérée.
- La progression hybride des points de compétence et celle des emplacements passifs sont compatibles mais ne sont pas confondues.
- La spécialisation verrouillée jusqu'au NG+ et le mélange de branches d'une même classe en NG+ restent inchangés.
- L'équilibrage de la fréquence de déblocage et de la disponibilité des passifs doit être testé ultérieurement.

### Questions ouvertes (non validées)
- Répartition des quatre déblocages supplémentaires entre niveaux et accomplissements, ainsi que les seuils et défis exacts.
- Barème de coût en emplacements des différents passifs.
- Conditions de changement des passifs équipés, compatibilités et équilibrage en NG+.

### Exécution et suivi
- **Réalisé :** ajout documentaire V7.1 et contrôle de conservation du texte V7.0.
- **Non réalisé :** implémentation Godot, tests en jeu, équilibrage et playtests.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V7.2 — Répartition des déblocages passifs (17 novembre 2026)

### Décision explicitement validée en conception
1. **Deux emplacements passifs supplémentaires sont débloqués par la progression en niveaux du héros.** **[Historique — BOU-J-EC02 : la condition de niveau est remplacée par les jalons de maîtrise V8.2 n°14–19 ; les autres conditions restent applicables.]**
2. **Deux autres emplacements passifs supplémentaires sont débloqués par des accomplissements ou défis.**
3. Le héros dispose initialement d'**un emplacement passif** ; la répartition **1 initial + 2 niveaux + 2 accomplissements = 5 emplacements maximum** respecte le plafond V7.0 et le principe hybride V7.1.

### Contrôle de cohérence avec V7.1
- Les points de compétence restent distincts des emplacements passifs ; aucun gain automatique à chaque niveau n'est impliqué.
- Les passifs puissants peuvent toujours occuper plusieurs emplacements ; les quatre emplacements actifs sont indépendants.
- Le verrouillage de la spécialisation jusqu'au NG+ et la possibilité de mélanger les branches d'une même classe en NG+ sont inchangés.
- La disponibilité réelle des passifs et le rythme d'accès aux cinq emplacements nécessiteront un équilibrage ultérieur.

### Questions ouvertes (non validées)
- Niveaux précis donnant accès aux deux emplacements liés à l'expérience.
- Nature et difficulté des deux accomplissements, leur caractère propre au héros ou commun à la compagnie, et leur rattrapage pour les recrues tardives.
- Coût en emplacements des passifs, modalités de changement des passifs équipés et équilibrage NG+.

### Exécution et suivi
- **Réalisé :** ajout documentaire de la décision V7.2 ; conservation du texte historique V7.1 vérifiée.
- **Non réalisé :** implémentation Godot, tests en jeu, équilibrage et playtests.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V7.3 — Nature des deux accomplissements ouvrant des emplacements passifs (17 novembre 2026)

### Décision explicitement validée en conception
1. Parmi les deux emplacements passifs supplémentaires liés aux accomplissements (V7.2), **un est associé à un défi individuel du héros**.
2. **L’autre est associé à un accomplissement collectif de la compagnie**.
3. La répartition reste **1 emplacement initial + 2 débloqués par niveaux + 1 par défi individuel + 1 par accomplissement collectif = 5 emplacements passifs maximum**.

### Contrôle de cohérence avec V7.2
- La progression demeure hybride, individuelle et collective, sans confondre points de compétence et emplacements passifs.
- Les emplacements actifs restent indépendants ; les passifs puissants peuvent occuper plusieurs emplacements.
- Les spécialisations sont exclusives pendant la première partie ; le mélange intraclasse en NG+ reste autorisé.
- Cette décision ne définit **ni le défi exact, ni l’accomplissement collectif exact, ni les modalités d’attribution aux héros recrutés après sa réalisation**.

### Questions ouvertes (non validées)
- L’accomplissement collectif donne-t-il immédiatement l’emplacement à tous les héros présents et futurs, ou nécessite-t-il une activation individuelle ?
- Conditions et difficulté du défi individuel, notamment pour les recrues tardives.
- Niveaux exacts des deux déblocages, coût des passifs en emplacements, règles de changement d’équipement et équilibrage NG+.

### Exécution et suivi
- **Réalisé :** mise à jour documentaire V7.3 et contrôle de conservation du contenu de V7.2.
- **Non réalisé :** implémentation Godot, tests en jeu, équilibrage et playtests.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V7.4 — Attribution collective automatique et progression personnelle des recrues (17 novembre 2026)

### Décisions explicitement validées en conception
1. L'emplacement passif lié à l'accomplissement collectif est attribué automatiquement à tous les héros, y compris ceux recrutés après l'obtention de cet accomplissement par la compagnie. L'accomplissement collectif demeure acquis pour la compagnie.
2. Pour débloquer les autres emplacements supplémentaires, il faut **jouer avec le héros concerné** : les deux emplacements liés à ses niveaux et celui lié à son défi individuel relèvent de sa progression personnelle, et ne sont pas automatiquement octroyés par les exploits des autres héros.
3. La répartition demeure **1 emplacement initial + 2 par niveaux personnels + 1 par défi individuel + 1 collectif automatique = 5 maximum**.

### Vérification de cohérence avec V7.3
- Compatible avec la progression hybride, la personnalisation des héros et l'importance du recrutement.
- Les quatre emplacements actifs restent séparés et les passifs puissants peuvent occuper plusieurs emplacements.
- Le choix exclusif de spécialisation avant NG+ et les combinaisons intraclasse en NG+ sont inchangés.
- L'accomplissement collectif ne remplace pas la progression personnelle du héros.

### Questions ouvertes (non validées)
- Comment les recrues arrivant avec un niveau initial élevé obtiennent-elles les emplacements liés aux niveaux : selon leurs niveaux atteints ou uniquement après leur recrutement ?
- Conditions et nature du défi individuel ; seuils de niveaux ; définition de l'accomplissement collectif ; coût des passifs en emplacements ; équilibrage.

### Exécution et suivi
- **Réalisé :** décision documentée et historique V7.3 préservé.
- **Non réalisé :** implémentation Godot, tests en jeu, équilibrage et playtests.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V7.5 — Recrues tardives : progression personnelle avec rattrapage (17 novembre 2026)

### Décision explicitement validée en conception
1. Les héros recrutés tardivement obtiennent les emplacements passifs liés aux niveaux au moyen d'une **progression personnelle après leur recrutement**, nécessitant de jouer avec le héros concerné.
2. Un **mécanisme de rattrapage** évite qu'une recrue tardive soit excessivement pénalisée par rapport aux héros déjà développés. Sa forme précise, ses conditions et son intensité ne sont pas encore définies.
3. L'emplacement associé à l'accomplissement collectif demeure attribué automatiquement à toutes les recrues concernées, conformément à V7.4 ; le défi individuel reste propre au héros.
4. La capacité maximale reste **1 initial + 2 liés à la progression personnelle par niveaux + 1 par défi individuel + 1 collectif = 5 emplacements passifs**, avec coût variable des passifs en emplacements.

### Vérification de cohérence avec V7.4
- La progression personnelle requise par V7.4 est maintenue : le rattrapage ne signifie pas l'attribution automatique des deux emplacements liés aux niveaux à l'arrivée d'un héros expérimenté. **[Historique — BOU-J-EC02 : la condition de niveau est remplacée par les jalons de maîtrise V8.2 n°14–19 ; les autres conditions restent applicables.]**
- L'acquis collectif ne dépend pas de la participation individuelle de la recrue.
- Les quatre emplacements actifs restent indépendants ; les spécialisations demeurent exclusives avant NG+ et combinables au sein d'une même classe en NG+.
- **À surveiller lors de la conception :** ne pas permettre au rattrapage de contourner le jeu effectif avec le héros ou le défi individuel.

### Questions ouvertes (non validées)
- Nature du rattrapage (expérience accélérée, seuils propres aux recrues, entraînement associé à des expéditions, autre) et ses limites.
- Niveaux exacts de déblocage des deux emplacements, conditions du défi individuel, détails de l'accomplissement collectif et coût en emplacements des passifs.
- Niveau de départ des recrues et éventuelles règles de progression au refuge.

### Exécution et suivi
- **Réalisé :** décision V7.5 intégrée au document maître ; contrôle de conservation du contenu historique V7.4.
- **Non réalisé :** implémentation Godot, tests en jeu, équilibrage, playtests.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V7.6 — Rattrapage hybride, entraînement au refuge et piste de défi individuel (17 novembre 2026)

### Décisions explicitement validées en conception depuis V7.5
1. Le rattrapage des recrues tardives est **hybride** : expérience accélérée lors des expéditions et entraînement au refuge. La progression personnelle et la participation aux expéditions restent nécessaires pour obtenir les emplacements liés aux niveaux ; le défi individuel n'est pas contourné.
2. L'entraînement dépend d'une **installation dédiée du refuge**, susceptible d'être construite ou débloquée au cours de la progression du refuge.
3. Cette installation est **améliorable**. Ses améliorations accroissent à la fois l'efficacité de l'entraînement et le **nombre de recrues pouvant s'entraîner simultanément**.
4. Le **nombre de niveaux de l'installation, les capacités exactes, les coûts et l'équilibrage** sont explicitement **reportés au chantier des bâtiments du refuge**. La suggestion de trois niveaux et les capacités illustratives de 1, 2 et 3 recrues **ne sont pas validées**.
5. L'emplacement collectif demeure attribué automatiquement aux recrues tardives ; les deux emplacements personnels liés aux niveaux et l'emplacement lié au défi individuel nécessitent de jouer avec le héros. **[Historique — BOU-J-EC02 : la condition de niveau est remplacée par les jalons de maîtrise V8.2 n°14–19 ; les autres conditions restent applicables.]**

### Orientation exprimée, non encore formalisée comme règle complète
- Pour le défi individuel débloquant un emplacement passif, préférence exprimée pour **vaincre un ennemi précis, élite ou mini-boss, conçu comme une faiblesse / un contre de la classe du héros**. À confirmer et préciser avant de considérer le cahier des charges du défi comme clos.
- **Non validé :** obligation de porter le coup final, simple participation ou contribution active du héros, défi propre à la classe ou à chaque héros, répétabilité, emplacement et accessibilité de l'ennemi, gestion de la mort ou de la capture.

### Contrôle de cohérence documentaire
- Compatible avec les cinq emplacements passifs maximum (1 initial + 2 niveaux personnels + 1 défi individuel + 1 collectif), et avec la progression des héros par participation aux expéditions.
- Compatible avec l'attachement aux héros, les classes distinctes et la progression du refuge.
- **Point de vigilance :** éviter qu'un défi de classe soit impossible pour une classe seule ou qu'une capture non létale rende impossible l'obtention du déblocage ; modalités à décider.

### Exécution
- **Réalisé :** consolidation des décisions explicitement validées depuis V7.5 et conservation de l'historique.
- **Non réalisé :** implémentation Godot, tests en jeu, calibrage des bonus, conception détaillée des bâtiments ou des adversaires de défi.
- **Suivi :** Avancement du chantier actuel : À évaluer ; avancement du projet global : À évaluer.


---
## V7.7 — Validation immédiate du défi individuel lors de la victoire (17 novembre 2026)

### Décisions explicitement validées en conception
1. Pour le défi individuel reposant sur la victoire contre un adversaire désigné, le héros concerné doit **contribuer activement au combat** ; sa simple présence dans l’équipe ne suffit pas.
2. **Porter le coup final n’est pas nécessaire** : une contribution réelle au combat est suffisante sous réserve de critères à préciser.
3. Le défi est **validé dès la victoire contre l’adversaire**, à condition que le héros ait contribué activement et **soit vivant au moment de cette victoire**. Le retour au refuge n’est pas requis pour valider le défi.
4. La mort des héros est définitive : une validation déjà obtenue ne ressuscite pas un héros décédé ensuite et ne transfère pas automatiquement sa récompense à un autre personnage.

### Cohérence avec les versions précédentes
- L’emplacement passif obtenu par défi reste **personnel** au héros, distinct des emplacements liés aux niveaux et de l’emplacement collectif automatique.
- Le retour au refuge ne conditionne pas la validation de ce défi, contrairement à d’autres mécanismes éventuels de sécurisation du butin ; ne pas les confondre.
- L’orientation vers un adversaire particulier opposé à la classe est mentionnée en V7.6 comme **piste**, non comme cahier des charges intégralement validé.

### Questions ouvertes (non validées)
- Critères mesurables de « contribution active » (attaque, soin, soutien, contrôle, etc.) et traitement des cas limites.
- Identité exacte de l’adversaire, lien à la classe ou au héros, accessibilité, répétabilité, victoire par capture et équilibrage.
- Éventuelle conséquence d’une mort ultérieure sur les archives ou la mémoire des exploits, sans transfert de récompense présumé.

### Exécution et suivi
- **Réalisé :** décision ajoutée au document maître, conservation du texte V7.6.
- **Non réalisé :** modification Godot, tests, validation d’équilibrage.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---
## V7.8 — Contribution offensive ou défensive au défi individuel (17 novembre 2026)

### Décision explicitement validée en conception
1. Pour valider sa contribution active contre l’adversaire désigné, le héros peut contribuer **offensivement ou défensivement**.
2. Les actions pertinentes comprennent notamment les **attaques**, l’application d’**altérations d’état**, les **soins utiles** et la **protection effective des alliés** pendant l’affrontement. Ces catégories illustrent le principe validé ; les critères précis de mesure restent à définir.
3. La simple présence dans le groupe ne suffit pas et **le coup final n’est pas obligatoire**.

### Règles antérieures conservées
- Le défi est validé **dès la victoire**, si le héros a contribué activement et est **vivant à ce moment-là** ; aucun retour au refuge n’est requis.
- La mort est définitive ; aucun transfert automatique de récompense à un autre héros.
- Le défi reste personnel, distinct des déblocages par niveaux et de l’accomplissement collectif.

### Questions ouvertes, non validées
- Comment mesurer une action réellement utile (soin sans restauration, protection sans attaque subie, altération résistée, etc.).
- Seuil éventuel de contribution, gestion des actions indirectes et victoire par capture.
- Identité précise de l’adversaire et modalités du défi.

### Exécution et suivi
- **Réalisé :** ajout de la décision V7.8 au document maître et contrôle de conservation intégrale de V7.7.
- **Non réalisé :** implémentation Godot, tests en jeu et équilibrage.
- **Chantier : 🟡 À CONSOLIDER.** Avancement du chantier actuel : À évaluer. Avancement du projet global : À évaluer.


---

## V7.8 — Grandes lignes du prologue, affinité et recrutement lié à la maîtresse d'armes (23 novembre 2026)

### Décisions validées par l'utilisateur
- Le prologue débute par une **cinématique d'ouverture**.
- **Après la cinématique**, le joueur arrive à la Guilde des aventuriers et **crée son héros ou son héroïne au moment de son inscription**.
- La personnalisation détaillée du protagoniste sera conçue ultérieurement : ne pas présenter comme validés les choix de classes, origines, morphologies, voix ou autres options.
- Après l'inscription, la compagnie de **quatre aventuriers** (protagoniste et trois compagnons) se forme avant la quête introductive « La cueillette ».
- Ne révéler **ni la signification du rang S ni l'omelette** avant le retour de cette quête.
- **Une seule jauge d'affinité par personnage**, qui englobe la confiance. Pas de seconde barre ni de jeu de gestion sociale.
- L'affinité progresse par les aventures, les décisions et les interactions scénarisées ; pas d'obligation d'entretien quotidien.
- **Chaque personnage important possède un passé, une personnalité singulière, des motivations, des contradictions et une évolution narrative.** Le joueur doit s'attacher aux personnages pour eux-mêmes, sans que le butin soit la seule motivation.
- **Principe directeur : « Le personnage est la récompense principale de la relation. Le butin n'est qu'un complément. »**
- Le joueur pourra **débloquer des héros grâce à sa relation avec la maîtresse d'armes**. Les modalités précises de rencontre, de disponibilité et de recrutement restent à concevoir.

### Cohérence avec les décisions antérieures
- La maîtresse d'armes a une planche visuelle validée, mais son identité narrative complète et ses mécaniques détaillées restent à préciser.
- Le déblocage de héros par affinité ne doit pas attribuer automatiquement les **deux emplacements passifs liés aux niveaux** ni celui du **défi individuel** : ils exigent une progression personnelle avec le héros concerné. **[Historique — BOU-J-EC02 : la condition de niveau est remplacée par les jalons de maîtrise V8.2 n°14–19 ; les autres conditions restent applicables.]**
- L'**emplacement passif collectif** est attribué automatiquement aux recrues tardives concernées, conformément aux décisions V7.4–V7.6.
- Le plafond antérieurement validé demeure **cinq emplacements passifs** (un initial, deux niveaux, un défi individuel, un collectif).
- Les héros recrutés tardivement disposent du **rattrapage hybride** déjà prévu (expéditions et entraînement au refuge), sans contourner leur progression personnelle.

### Questions ouvertes
- Quels héros sont liés à la maîtresse d'armes et pourquoi ?
- L'affinité donne-t-elle accès à une rencontre, à une épreuve ou directement à une proposition de recrutement ?
- Quelles histoires individuelles, motivations et conditions narratives différencient ces héros ?
- Quels seuils et événements d'affinité sont nécessaires ? Rien n'est fixé à ce stade.

### État d'exécution
- **Terminé :** consolidation documentaire des grandes lignes et conservation intégrale des sections antérieures.
- **Non réalisé :** intégration du créateur de personnage, moteur d'affinité et recrutement des héros dans Godot ; aucun test de jeu.
- **Suivi :** avancement du chantier actuel : À évaluer ; avancement du projet global LITD 1 : À évaluer.


---

### Complément narratif — La Cueillette (réconciliation du 30 novembre 2026)

Source : [référence narrative consolidée V0.4 du 18 novembre](../research/litd1_personnages/PROLOGUE_LA_CUEILLETTE_REFERENCE_NARRATIVE_CONSOLIDEE_V0_4.md), PR #622 ; confirmation utilisateur du 30 novembre sur la compagnie (PR #671, fusionnée le 30 novembre 2026). Décisions rapportées par ces sources, non validation runtime. V7.8 et les arbitrages explicites ultérieurs prévalent sur les formulations historiques incompatibles.

- PRO-01 à 03 : Wei veut que son nom ne soit pas oublié (ambition et sortie de la pauvreté dans V0.4) ; Mara veut ouvrir une auberge et devenir cheffe reconnue ; Sami veut partager les savoirs dans une bibliothèque ouverte à tous. Noms provisoires, origines et roster technique non assignés.
- PRO-04 : aucun passé, personnalité, réaction émotionnelle ou vengeance imposés au protagoniste.
- PRO-05 à 06 : tutoriel organique (carte à nœuds, exploration, récolte, équipement, combats ordinaires) ; XP invisible, aucune notification de niveau ni Journal de quêtes pendant le prologue.
- PRO-07 à 08 : Mara cuisine au premier feu de camp ; soins, repas et discussions ; aucune action Dormir, aucune cuisine autonome avant héritage.
- PRO-09 à 11 : récolte achevée avant l'embuscade sur le retour ; perte partielle des champignons pendant le combat ; mort définitive des trois compagnons.
- PRO-12 à 13 : récupérer les trois carnets après le combat, sans récompense joyeuse ; après la conclusion à la Guilde seulement, Wei débloque Techniques/progression, Mara cuisine autonome, Sami Archives/Bestiaire/Journal de quêtes.
- PRO-14 à 15 : demi-prime pour livraison partielle ; révélation du rang S (Stagiaire, rang le plus bas) et de l'omelette personnelle du maître uniquement au retour ; erreur administrative, excuses sincères puis retour à sa préoccupation dérisoire. Guilde non intrinsèquement corrompue.

**Combat final — contraintes rapportées par V0.4 :** combat 2D continu au tour par tour, sans cinématique intermédiaire (cinématique d'ouverture V7.8 conservée) ; majorité des attaques visant les compagnons, protagoniste pouvant être blessé mais devant survivre à cette seule rencontre ; élite trop puissante pour être vaincue par la compagnie, dégâts et amputations possibles selon les règles anatomiques, aucune immunité cachée. Issue narrative : trois décès définitifs, acquisition du statut Némésis, évolution en mini-boss et fuite.

**Préséance et réserves :** ARCH-06 et ARCH-12 gouvernent attribution des décès et acquisition du statut dès le premier décès définitif attribuable ; promotions selon les règles existantes. ARCH-05/V7.41 gouvernent la fuite, ARCH-07 la capture et le recrutement. La fuite narrative obligatoire et la fuite normalement interruptible restent à réconcilier explicitement ; aucune exception supplémentaire autorisée ici. Protection du protagoniste contre afflictions et dégâts différés, conséquences physiques, cause de fuite, ciblage, équilibre extrême, dialogues, casting et conversion XP restent à spécifier/tester. La déstabilisation physiologique et la quête pilote restent des propositions. Aucun code ni test runtime réalisé par cette consolidation.

## V7.9 — Niveau des héros débloqués par la maîtresse d’armes (23 novembre 2026)

**Décision validée :** tout héros débloqué grâce à la relation avec la maîtresse d’armes rejoint le groupe **au même niveau que le héros principal au moment de son recrutement**. Aucun rattrapage de niveau n’est requis pour cette catégorie de héros.

**Périmètre :** cette règle concerne les héros débloqués par la maîtresse d’armes ; elle ne remplace pas les règles de recrutement des autres personnages.

**Distinction importante :** égalité de niveau ne signifie pas attribution automatique de toutes les récompenses, épreuves ou étapes personnelles. Les modalités précises d’accès aux emplacements passifs liés au niveau pour ces héros doivent être arbitrées, afin d’éviter toute contradiction avec les règles antérieures.

**Non décidé :** ajustement des compétences et équipements au recrutement, évolution ultérieure du niveau, modalités des déblocages passifs et histoires individuelles.

**État :** décision de conception enregistrée, aucune implémentation ou validation Godot.


---

## V8.0 — Compétences des héros débloqués par la maîtresse d’armes (23 novembre 2026)

**Décision validée :** ces héros sont recrutés au **même niveau que le protagoniste** et arrivent avec leur **arbre de compétences et leurs compétences évolutives remis à zéro**, sans spécialisation de combat prédéfinie. Le joueur choisit lui-même leur orientation de combat en développant leur arbre.

**Interprétation à confirmer :** pour permettre une répartition équitable, mettre à disposition les points de compétences correspondant à leur niveau actuel. Le barème exact et les éventuelles compétences innées ou contraintes propres au personnage ne sont pas encore arbitrés.

**À préserver :** chaque héros conserve son identité, son histoire, sa personnalité et ses spécificités narratives ; la remise à zéro ne signifie pas suppression de ces caractéristiques.

**À arbitrer :** modalités de distribution des points, compétences initiales indispensables, conséquences sur les passifs et les emplacements liés aux niveaux, compatibilité avec les règles de progression antérieures.

**État :** décision de conception consignée ; aucune modification du gameplay ni test dans Godot.


---

# Addendum de réconciliation — décisions antérieures confirmées (24 novembre 2026)

**Portée :** cet addendum complète la base V8.3 par des décisions utilisateur antérieures retrouvées directement. Il n’actualise pas les détails non prouvés des PR #619/#620/#641. Le texte source V8.3 du 23 novembre est conservé intégralement dans `docs/conception/archive/LITD1_DOCUMENT_MAITRE_V8.3_SOURCE_2026-11-23.md`.

## Méthode de conception — recherche comparative obligatoire

**Date de validation :** 17 novembre 2026 à 14:26:20 UTC (15:26:20, heure de Paris).  
**Règle validée :** « Recherche comparative obligatoire avant chaque arbitrage de conception à choix multiples ».  
**Portée :** règle de méthode; elle ne valide aucune mécanique de gameplay.  
**Paramètres ouverts :** la règle établit le préalable comparatif et l’arbitrage explicite; les sous-étapes plus détaillées de la PR #619 ne sont pas toutes attestées séparément comme texte utilisateur approuvé.

## Némésis — rivalité et droit de fuite

### Orientation de comportement

**Date de validation retrouvée :** 17 novembre 2026 à 15:11 UTC (16:11 Paris).  
**Principe approuvé :** orientation C visant à éviter les fuites répétitives tout en conservant un comportement crédible du Némésis. Le verbatim complet du message d’approbation n’est pas récupéré; aucune modalité d’implémentation n’est déduite.

### Équipement récupéré par les ennemis — décision distincte (16 novembre 2026)

- Les ennemis peuvent récupérer et utiliser des armes et armures abandonnées ainsi que leurs effets, sous réserve de compatibilité morphologique.
- L'équipement récupéré peut modifier leur rôle, leurs caractéristiques, capacités et comportement; un ennemi peut progresser d'ordinaire à élite puis mini-boss tout en conservant l'équipement. Cette évolution ne crée pas à elle seule un Némésis : le statut Némésis nécessite qu'il tue un héros.
- Un ennemi ayant tué un héros peut récupérer un objet choisi aléatoirement parmi les objets de ce héros; les règles d'application des bonus passifs sont distinctes de l'attribution des objets. Les bonus passifs identiques ne s'additionnent pas : retenir la valeur la plus élevée.
- L'équipement récupéré peut être visible si la morphologie le permet. Élites, mini-boss et Némésis ont la même préférence pour les objets de rang élevé. L'ennemi conserve les objets récupérés jusqu'à sa propre mort.
- Les choix de calcul détaillés et leur implémentation/tests restent à vérifier; ne pas présenter ces règles de conception comme déjà opérationnelles.

### Système Némésis — décisions directes retrouvées

- **Déclenchement :** validation du 17 novembre 2026 à 14:37 UTC : seuls les exploits majeurs déclenchent le statut Némésis; tuer définitivement un héros suffit à le déclencher.
- **Puissance initiale :** validation du 17 novembre à 14:41 UTC : le bonus dépend du rang d'origine — élevé pour un ennemi normal, intermédiaire pour une élite, faible pour un mini-boss. Les valeurs restent à équilibrer.
- **Victimes ultérieures :** un Némésis gagne un bonus additionnel après chaque héros tué; ce bonus est indépendant de son rang d'origine. Son montant et ses limites restent ouverts.
- **Promotions :** validation du 17 novembre à 14:47 UTC : progression hybride Ennemi → Némésis → Mini-boss → Boss émergent. Des exploits non létaux peuvent accélérer les promotions. Les chiffres sont reportés.
- **Fuite :** validation du 17 novembre à 14:57 UTC : règle hybride comprenant des fuites annoncées et interceptables, ainsi que des fuites immédiates pour certaines capacités; interruption par contrôle ou dégâts selon des modalités hybrides, paramètres ouverts.
- **Correction ultérieure de catégorie :** le 18 novembre 2026 à 14:48 UTC, l'utilisateur a précisé que les ennemis normaux, les élites et les mini-boss peuvent fuir; les boss établis ne fuient pas; un mini-boss évoluant en boss peut exceptionnellement fuir pendant sa transformation. Cela remplace la règle antérieure selon laquelle seuls les Némésis pouvaient fuir.
- **Rivalité :** l'option A « Rivalité par exploit » reste validée; l'orientation C vise à éviter les fuites répétitives tout en gardant un Némésis crédible. Articuler ces principes sans annuler les catégories de fuite autorisées ci-dessus.
- **À équilibrer / préciser :** valeurs des bonus, seuils et rythme des promotions, définition des exploits majeurs, fréquence des fuites, conditions précises d'interception/interruption et persistance. L'équipement récupéré constitue une décision antérieure séparée, datée du 16 novembre et reprise ci-dessus; ne pas confondre ses règles générales avec le déclenchement du statut Némésis.

## Statut des autres PR

- La carte à nœuds qui remplace l’exploration 3D isométrique et maintient les combats 2D est déjà une décision de V8.3 n°1; la question correspondante de la PR #641 est dépassée.
- Les précisions topologiques, de renouvellement hybride et d’évolution du monde écrites dans #641 restent propositions tant qu’une validation utilisateur directe n’est pas retrouvée.
- La demande utilisateur du 23 novembre d’ajouter des cas de clés consommables, blocages irréversibles, passages secrets, retours contextuels au refuge, conséquences persistantes, transformations de carte, dépassement du budget et validation JSON Schema porte sur le périmètre des tests du validateur; elle ne vaut pas à elle seule approbation des règles de gameplay sous-jacentes.
- Les fixtures et le schéma V0 de #641 restent isolés pour une revue de compatibilité; aucun fichier V0 original n’est remplacé dans cette PR.

---

**Séparation des statuts :** décisions de conception ci-dessus; intégration documentaire proposée; aucune implémentation runtime ni test de gameplay n’est revendiqué par cet addendum.

---

## ARCH-01 — Missions simultanées selon leur compatibilité (25 novembre 2026)

**VALIDÉ EN CONCEPTION — option C.** Accord explicite : « Pour LITD 1, je valide explicitement l'option C de l'arbitrage ARCH-01 concernant les missions simultanées selon leur compatibilité, avec les douze règles complémentaires proposées. »

Le joueur peut poursuivre plusieurs missions pendant une même expédition, à condition que leurs objectifs et leurs conditions soient compatibles.

Précision MAP-PT-001 (30 novembre 2026) : toutes les quêtes acceptées avant un même départ de la Guilde partagent une seule génération ; les quêtes commencées après le départ ne déclenchent aucune recomposition.

1. Une expédition peut permettre de poursuivre plusieurs missions.
2. Les missions doivent respecter le périmètre régional de l'expédition.
3. Une mission peut progresser sans être entièrement accomplie.
4. Des missions peuvent être découvertes pendant l'exploration.
5. Une même action peut faire progresser plusieurs missions compatibles.
6. Les missions incompatibles doivent être clairement identifiées.
7. L'accomplissement d'une mission ne termine pas automatiquement l'expédition.
8. L'abandon d'une mission n'entraîne pas automatiquement l'abandon des autres.
9. Chaque mission conserve son propre état de progression.
10. Les conséquences réellement survenues persistent.
11. Une récompense ne peut pas être attribuée plusieurs fois pour le même accomplissement.
12. Les missions personnelles respectent les règles de mort définitive des héros concernés.

Dépendances documentaires : V3.2, V4.9, V7.49, V7.50 et V8.3 ; vérification exhaustive des contradictions et paramètres de compatibilité restant à effectuer. Aucun plafond numérique, algorithme de compatibilité ou nouveau comportement de sauvegarde n'est décidé par cet arbitrage. Implémentation et tests non vérifiés. Aucun changement moteur ni fusion. Avancements chantier/global : à évaluer.

## ARCH-02 — Renouvellement hybride contextuel (25 novembre 2026)

**VALIDÉ EN CONCEPTION — option C.** Accord explicite : « Pour LITD 1, je valide explicitement l'option C de l'arbitrage ARCH-02 concernant le renouvellement hybride contextuel, avec les quinze règles complémentaires et les modifications des décisions antérieures proposées. »

Le renouvellement ordinaire des ennemis et des coffres dépend principalement des nouvelles expéditions. Pendant une même expédition, de nouveaux dangers peuvent apparaître lorsque le contexte du monde le justifie. La simple acceptation d'une mission ne provoque plus de renouvellement automatique.

1. Une nouvelle expédition permet le renouvellement des ennemis ordinaires admissibles.
2. Les coffres renouvelables peuvent être réapprovisionnés entre expéditions.
3. Accepter une nouvelle mission pendant une expédition ne renouvelle pas automatiquement les ennemis.
4. Accomplir une mission ne provoque aucun renouvellement automatique.
5. Abandonner une mission ne provoque aucun renouvellement automatique.
6. Plusieurs missions simultanées partagent le même état effectif du monde.
7. Les ennemis éliminés ne réapparaissent pas simplement parce qu'une autre mission est activée.
8. De nouveaux ennemis peuvent apparaître pendant une expédition si un événement, une mission ou une évolution du monde le justifie.
9. Les chemins sécurisés conservent leur sécurité tant qu'aucun changement contextuel ne la remet en cause.
10. Les destructions de repaires et leurs conséquences persistent.
11. Les ennemis uniques, Némésis, objets uniques et événements persistants restent soumis à leurs propres règles.
12. Les ressources récoltables conservent leur système de régénération fondé sur le temps du jeu.
13. La reprise d'une mission conserve sa progression et ses conséquences, sans imposer la restauration d'une ancienne carte incompatible avec l'état actuel du monde.
14. Aucun changement de mission, aller-retour ou rechargement de sauvegarde ne doit permettre de provoquer artificiellement un renouvellement.
15. Les renouvellements et leurs conséquences sont enregistrés dans la sauvegarde, sans duplication ni nouveau tirage lors de la reprise d'un résultat confirmé.

### Modifications antérieures explicitement approuvées
- V5.0, règle 2 : renouvellement ordinaire principalement lié à l'expédition plutôt qu'à la mission.
- V5.1, règle 3 : adaptation du déclencheur de renouvellement.
- V7.40, règle 1 : suppression du renouvellement automatique à chaque nouvelle mission.
- V7.40, règle 6 : adaptation du renouvellement des coffres.
- V7.50 : actualisation de la spécification consolidée.

Toutes les autres règles compatibles sont conservées. Les références V7.40 et V7.50 désignent les sections historiques du commit f558dbf, restant à réconcilier. Aucun seuil ou algorithme supplémentaire validé. Aucun test runtime.

## Traçabilité de la réconciliation du 25 novembre 2026

ARCH-01 repris intégralement du commit f558dbf08872128f1c22fb8764a9d954ad877c37. ARCH-02 provient de l'accord explicite du 25 novembre. Ces deux décisions constituent des exceptions désormais explicitement validées au statut de proposition des précisions de #641 mentionné dans l'addendum du 24 novembre. Les « go » autorisent la poursuite, jamais la validation métier. Les propositions V7.82–V7.87 fondées uniquement sur ces messages restent en quarantaine ; prototypes combat V0.1–V0.4 expérimentaux, V0.5 suspendue. Rectificatifs historiques : 78a5d4f et 401fd6f. Réconcilier individuellement les autres décisions avec les accords explicites, préserver les archives, ne pas restaurer le master concurrent de #641. Aucun changement moteur. Avancements chantier/global : à évaluer.


---

## Réconciliation des cartes — 25 novembre 2026

Les accords explicites du 22 novembre concernant le contrôle de validité (option C, dix règles) et la stabilité et évolution contextuelle (option C, dix règles) sont attestés dans les échanges utilisateur. Le texte ci-dessous est repris du registre historique du 23 novembre (commit f558dbf08872128f1c22fb8764a9d954ad877c37) ; l'identité mot à mot avec les propositions conversationnelles originales n'est pas vérifiée. Ces sections constituent des exceptions documentées au statut de proposition des précisions #641. Les références historiques non encore réconciliées ne sont pas validées par transitivité.

## V7.38 — Double contrôle de validité des cartes et mécanisme de secours (23 novembre 2026)

**VALIDÉ EN CONCEPTION : option C et dix règles complémentaires, explicitement choisies par l'utilisateur.** Génération sous contraintes puis validation indépendante avant utilisation des cartes régionales et internes des donjons. Contrôles obligatoires : 1. Accessibilité des objectifs obligatoires lorsque leurs prérequis sont réunis ; 2. absence de zones obligatoires accidentellement isolées ; 3. dépendances clés, portes, énigmes et quêtes ; 4. retour et sortie conformément aux restrictions narratives autorisées ; 5. cohérence écologique, territoriale et artistique ; 6. absence de duplication des personnages, objets et événements uniques ; 7. respect intégral des conséquences persistantes ; 8. limites de taille, densité et difficulté ; 9. sauvegarde de la configuration validée et vérification de restitution après interruption ; 10. tentatives limitées, secours compatible lui-même validé ou arrêt sécurisé sans perte de progression. Aucun contournement des contraintes narratives. Prévoir tests automatisés de nombreuses graines, dépendances circulaires, itinéraires conditionnels, régénération après décès/retraite/Game Over, interruptions et reprise, traçabilité des graines et anomalies, puis tests humains d'équilibrage. Ces tests sont planifiés, non exécutés.

**Traçabilité :** validation explicite de l'option C concernant le contrôle de validité des cartes avec les dix règles complémentaires. Huit axes de conception détaillée arbitrés sur huit ; audit transversal et paramètres techniques encore ouverts. Mise à jour documentaire uniquement ; aucun développement ni test en jeu. **Statut : 🟡 À CONSOLIDER avant clôture. Avancement des arbitrages : 8/8 ; avancement du chantier complet et du projet global : À évaluer.**

---

## V7.43 — Structure stable et transformations contextuelles des cartes (23 novembre 2026)

**VALIDÉ EN CONCEPTION : option C et dix règles complémentaires explicitement approuvées.** 1. Conservation de la configuration initiale pendant l'expédition. 2. Toute transformation a une cause identifiable dans le monde. 3. Ouverture, fermeture, restauration ou destruction possibles de passages. 4. Transformation locale ou apparition d'un lieu si le contexte le justifie. 5. Distinction entre transformations temporaires et permanentes. 6. Conservation des découvertes antérieures même obsolètes. 7. Révélation des changements selon les règles de reconnaissance et renseignements. 8. Validation automatique après chaque transformation. 9. Sauvegarde des transformations et conséquences. 10. Aucune recomposition aléatoire globale pendant une même expédition. Les architectures impossibles restent soumises aux contrôles de validité et de sauvegarde. Concilier V7.17, V7.19, V7.36 et V7.38 ; exemples environnementaux indicatifs, non validés individuellement.

**Traçabilité :** validation explicite de l'option C concernant la stabilité et l'évolution contextuelle des cartes avec les dix règles complémentaires. Consolidation : 2/4 arbitrages validés. Mise à jour documentaire uniquement, aucun test runtime. Statut : 🟡 À CONSOLIDER. Avancement global : À évaluer.

### Articulation avec ARCH-01 et ARCH-02

La carte et l'état effectif du monde sont communs aux missions compatibles. Accepter, accomplir ou abandonner une mission ne déclenche pas de régénération automatique. Les transformations contextuelles restent soumises aux contrôles de validité et de persistance. Le renouvellement des rencontres suit ARCH-02 ; il ne constitue pas une autorisation de recomposition globale intra-expédition. Cette articulation est une déduction des décisions existantes, sans nouvel arbitrage. V7.19 et V7.24 retrouvées dans l'historique, à rapprocher des accords originaux avant promotion normative. Algorithmes, limites numériques, critères artistiques et tests runtime restent ouverts. Aucun moteur ni archive modifié.


---

## ARCH-03 — Génération procédurale hybride structurée des cartes (25 novembre 2026)

**VALIDÉ EN CONCEPTION — option C.** Accord explicite : « Pour LITD 1, je valide explicitement l'option C de l'arbitrage ARCH-03 concernant la génération procédurale hybride structurée des cartes, avec les douze règles complémentaires proposées. Enregistre cette décision et réconcilie V7.19 et V7.24. »

1. Chaque région possède sa propre bibliothèque de lieux, rencontres et événements conçus manuellement.
2. Chaque départ effectif de la Guilde pour une quête ou une expédition produit une seule configuration procédurale des régions et donjons concernés, quel que soit le nombre de quêtes. Voir MAP-PT-001 (30 novembre 2026).
3. L'assemblage respecte l'identité artistique, écologique et territoriale de la région.
4. Les contraintes narratives prévalent sur les choix aléatoires.
5. Les objectifs obligatoires restent accessibles lorsque leurs prérequis sont réunis.
6. Les itinéraires alternatifs et passages secrets sont pris en compte dans la génération.
7. Les événements uniques et conséquences persistantes sont conservés entre expéditions.
8. La configuration reste stable pendant une même expédition, hors transformations contextuelles autorisées.
9. Le brouillard de guerre intégral permet la découverte progressive de la nouvelle configuration.
10. Les retours sur des nœuds déjà visités conservent les découvertes effectuées pendant l'expédition.
11. La génération et les transformations respectent les dix contrôles de validité V7.38.
12. Les cartes régionales et les donjons respectent les principes de génération hybride, de sauvegarde et de reprise.

Les dimensions, la densité, les algorithmes et les proportions des différents types de nœuds restent à déterminer.

### Réconciliation V7.19 et V7.24

ARCH-03 confirme les principes communs de ces sections historiques : nouvelle configuration par départ de la Guilde pour une quête ou expédition, stabilité jusqu'au retour, découverte progressive, identité régionale, assemblage sous contraintes et persistance. MAP-PT-001 précise le déclencheur et prévaut sur les formulations historiques V7.19 et V7.24, conservées comme provenance. ARCH-03 fait autorité ; les formulations historiques ci-dessous sont conservées comme provenance, sans prétendre avoir retrouvé leurs accords originaux ni valider par transitivité leurs références. ARCH-01, ARCH-02, V7.38 et V7.43 restent applicables. Aucun changement de mission ne déclenche de recomposition automatique. Aucun code ou test runtime modifié.

### Sources historiques (commit f558dbf)

#### V7.19 — Justification du brouillard intégral : génération procédurale (23 novembre 2026)

L'utilisateur précise que le choix du brouillard de guerre intégral (V7.18) est également motivé par le caractère procédural de la carte à chaque visite. Cette précision rejoint la règle antérieure de configuration stable pendant une même expédition et renouvelée à l'expédition suivante.
- Nouvelle expédition : nouvelle configuration procédurale de la carte, à découvrir progressivement.
- Retour sur un nœud pendant la même expédition : conserver la configuration et les découvertes de cette expédition ; appliquer V7.16 et V7.17.
- Préserver l'identité des régions, les événements uniques résolus et les conséquences persistantes malgré le renouvellement de la disposition.
- L'interprétation de « chaque visite » comme nouvelle expédition, plutôt que chaque passage sur un nœud, découle des règles antérieures ; les modalités exactes de génération et de conservation des connaissances restent à définir.

**Exécution :** précision documentaire, sans implémentation ni test Godot.

#### V7.24 — Génération procédurale hybride structurée des cartes régionales (23 novembre 2026)

**VALIDÉ EN CONCEPTION : option C, explicitement choisie par l'utilisateur.** Bibliothèques régionales de lieux, rencontres et événements conçus manuellement, assemblés procéduralement à chaque nouvelle expédition sous contraintes narratives et régionales. Respecter l'identité artistique et les biomes, l'accessibilité des objectifs obligatoires lorsque leurs prérequis sont remplis, les itinéraires alternatifs et accès secrets, la cohérence des rencontres, la persistance des conséquences et événements uniques, l'absence de blocage involontaire et la stabilité de la configuration pendant l'expédition, sauvegarde et reprise comprises. Conserver les décisions V7.15–V7.23 et la génération hybride des donjons déjà documentée. Dimensions, densité, répartition des nœuds, algorithmes et valeurs restent à spécifier.

**Traçabilité :** validation explicite de l'option C concernant la génération procédurale des cartes régionales. Mise à jour documentaire uniquement ; aucun développement ni test en jeu. **Statut : 🟡 À CONSOLIDER. Avancement du chantier détaillé et du projet global : À évaluer.**


---

## Réconciliation des guet-apens — 25 novembre 2026

Accord explicite retrouvé dans les échanges du 22 novembre : option C concernant l'intégration des guet-apens, avec dix règles complémentaires. Transcription historique du 23 novembre reprise ci-dessous depuis f558dbf08872128f1c22fb8764a9d954ad877c37 ; identité mot à mot avec la proposition conversationnelle originale non vérifiée.

## V7.45 — Intégration hybride contextuelle des guet-apens (23 novembre 2026)

**VALIDÉ EN CONCEPTION : option C et dix règles complémentaires explicitement approuvées.** 1. Ratio cible 35 % détectables / 65 % indétectables sur l'ensemble des guet-apens procéduraux, non par carte. 2. Guet-apens scénarisés soumis aux contraintes narratives et comptabilisés séparément. 3. Caractère détectable fixé à la génération. 4. Détection contextuelle par aptitudes, observation et bestiaire. 5. Aucun spécialiste ne garantit la détection systématique. 6. Détection seule insuffisante pour déjouer. 7. Guet-apens déjoué si évité, neutralisé ou avantage de surprise effectivement supprimé. 8. Attaque préventive seulement si ennemis localisés et accessibles. 9. Si combat après guet-apens déjoué, léger bonus collectif d'initiative au premier round uniquement, sans PA supplémentaire. 10. Aucun nouveau tirage artificiel par aller-retour ou rechargement en contexte inchangé. Pièges mécaniques autonomes hors ratio en attente d'arbitrage spécifique. Aucune poursuite ennemie. Paramètres statistiques et tests restent à définir.

**Traçabilité :** validation explicite de l'option C concernant l'intégration des guet-apens avec les dix règles complémentaires. Consolidation : 3/4 arbitrages validés. Mise à jour documentaire uniquement ; aucun test runtime. Statut : 🟡 À CONSOLIDER. Avancement global : À évaluer.

### Articulation et limites

V7.45 précise V4.6 (dénominateur procédural, scénarisés séparés), V4.3–V4.4 (définition de déjoué, bonus uniquement si combat). La règle historique V4.3–V4.4 de consommation du PA normal du premier tour lors d'une attaque préventive reste à rapprocher des décisions tactiques originales ; aucune action gratuite ajoutée. V3.6 exclut la poursuite continue. ARCH-01/02/03 impliquent que les changements de mission ne relancent pas le tirage et que les guet-apens persistants respectent l'état du monde et les transformations contextuelles validées. V8.3 impose la conservation des résultats confirmés sans nouveau tirage. Cette articulation est déduite des règles existantes, pas un nouvel arbitrage. Les pièges mécaniques autonomes, le montant du bonus, les effets précis de surprise, les familles de guet-apens, les modalités de retraite et le comportement des coffres-créatures restent à réconcilier ou arbitrer ; ne pas promouvoir les propositions V3.7/V3.8 par transitivité. Aucun code ni test runtime modifié.


---

## Réconciliation des secrets et renseignements — 25 novembre 2026

Reprise des sections V7.27, V7.29 et V7.30 du commit historique f558dbf08872128f1c22fb8764a9d954ad877c37, contenant chacune une citation d'accord explicite. Les citations sont attestées par ce registre historique ; les messages originaux et le verbatim intégral des propositions n'ont pas été vérifiés indépendamment.

## V7.27 — Reconnaissance et renseignements hybrides (23 novembre 2026)

**VALIDÉ EN CONCEPTION : option C, explicitement choisie par l'utilisateur.** Combiner découverte physique, reconnaissance des héros, renseignements des PNJ et archives de la Guilde. Un renseignement peut signaler un lieu sans révéler son itinéraire. Préserver le brouillard intégral, la génération procédurale entre expéditions, la stabilité pendant une expédition et les conséquences persistantes. Distinguer connaissances durables et renseignements dépendant de la configuration actuelle ; les anciens itinéraires ne sont pas automatiquement valables. La connaissance et la sécurisation d'un lieu sont distinctes. Les fonctions détaillées des PNJ, niveaux de connaissance, fiabilité, portée, coûts et conditions de reconnaissance restent des propositions à arbitrer, sans validation implicite.

**Traçabilité :** « Je valide l'option C : renseignements hybrides. Enregistre la décision dans le document maître et poursuis les arbitrages. » Mise à jour documentaire uniquement, aucun test en jeu. Statut : 🟡 À CONSOLIDER pour l'implémentation. Avancement du chantier détaillé et du projet global : À évaluer.

---

## V7.29 — Découverte hybride des passages et lieux secrets (23 novembre 2026)

**VALIDÉ EN CONCEPTION : option C et règles complémentaires, explicitement choisies par l'utilisateur.** Combiner aptitudes des héros, observation du joueur, renseignements et interactions contextuelles. Certains secrets sont découvrables sans spécialiste ; les spécialistes facilitent la recherche sans garantir toutes les découvertes. Les secrets peuvent mener à des raccourcis, trésors, créatures, quêtes ou révélations narratives. Les simples allers-retours ne déclenchent pas de nouveaux tirages de détection. Aucun secret facultatif ne doit bloquer involontairement la quête principale. Distinguer découverte et ouverture éventuelle ; les conditions précises, clés, aptitudes, énigmes, seuils et modalités de détection restent à spécifier. Préserver V7.27 et les contraintes de génération et de persistance antérieures.

**Traçabilité :** « Je valide l'option C : découverte hybride des secrets, avec les règles complémentaires proposées. Enregistre et poursuis. » Mise à jour documentaire uniquement ; aucun développement ni test en jeu. Statut : 🟡 À CONSOLIDER pour l'implémentation.

---

## V7.30 — Fiabilité contextuelle des renseignements (23 novembre 2026)

**VALIDÉ EN CONCEPTION : option C, quatre catégories et règles complémentaires explicitement approuvées.** La fiabilité dépend de la provenance, de l'ancienneté, de la nature du renseignement et des motivations de son auteur. Catégories : connaissances permanentes (histoire, mythologie, propriétés des créatures, identité des lieux) conservées ; renseignements géographiques à actualiser selon la génération ; renseignements temporaires (ennemis, embuscades, ressources) susceptibles d'obsolescence ; rumeurs et témoignages partiels, erronés ou mensongers à confirmer. Aucun faux renseignement arbitraire ; mensonges justifiés narrativement ou contextuellement ; affinités susceptibles d'améliorer la qualité ; recoupement des sources possible ; archives conservant les renseignements anciens même obsolètes ; interface distinguant confirmation et rumeur ; aucune erreur ne doit bloquer définitivement la progression principale. Préserver V7.27 et V7.29. Les durées, seuils, règles de présentation et modalités de recoupement restent à spécifier.

**Traçabilité :** « Je valide l'option C : fiabilité contextuelle des renseignements, avec les quatre catégories et les règles complémentaires proposées. Enregistre et poursuis. » Mise à jour documentaire uniquement, sans développement ni test en jeu.

### Articulation avec les décisions réconciliées

ARCH-03 intègre les passages secrets dans la génération ; V7.38 contrôle l'accessibilité des objectifs obligatoires et les dépendances ; V7.43 encadre les transformations et la conservation des découvertes. V7.29 distingue découverte et ouverture et exclut les nouveaux tirages par simples allers-retours. ARCH-01/02 excluent une recomposition ou un renouvellement automatique par changement de mission. V7.27/30 distinguent connaissance durable et itinéraire dépendant de la configuration : conserver les renseignements anciens sans garantir leur validité actuelle. V8.3 impose la persistance des résultats confirmés. Ces articulations sont des déductions documentaires, non des arbitrages supplémentaires. Aucun secret facultatif ne doit bloquer involontairement la quête principale ; ne pas déduire une interdiction générale des prérequis narratifs obligatoires. Les conditions de clés consommables, coûts, seuils, énigmes et conséquences narratives spécifiques restent à préciser ; la demande de tests ne valide pas leurs règles métier. V7.28 retrouvée mais accord original non cité dans cette section, à vérifier séparément. Aucun code ni test runtime modifié.


---

## Réconciliation du retour au refuge — 25 novembre 2026

Accord explicite du 22 novembre : option C concernant le retour immédiat au refuge avec douze règles complémentaires. Transcription historique du 23 novembre reprise depuis f558dbf08872128f1c22fb8764a9d954ad877c37 ; identité mot à mot avec la proposition conversationnelle originale non vérifiée.

## V7.49 — Retour immédiat contextuel au refuge (23 novembre 2026)

**VALIDÉ EN CONCEPTION : option C et douze règles complémentaires explicitement approuvées.** 1. Retour immédiat depuis cartes régionales et donjons. 2. Aucun trajet inverse systématique. 3. Avant ou après accomplissement de mission. 4. Interdit en combat actif, retraite distincte. 5. Bloqué pendant résolution d'une menace immédiate incompatible avec extraction. 6. Restrictions scénarisées justifiées et communiquées. 7. Motif de toute interdiction affiché. 8. Traitement explicite des héros immobilisés, capturés ou séparés avant confirmation, sans mort automatique. 9. Conservation blessures, pertes, équipements et conséquences selon leurs règles. 10. Aucune pénalité narrative permanente liée au seul abandon. 11. Sauvegarde transactionnelle du retour, prévention des duplications et pertes accidentelles. 12. Aucune poursuite ni réapparition artificielle provoquée par la demande. La dangerosité générale ne suffit pas à bloquer. Le retour clôt l'expédition ; une nouvelle expédition génère une nouvelle carte sans effacer les conséquences de mission. Poursuite de l'exploration possible après accomplissement. Les modalités détaillées de traitement des héros séparés restent à spécifier.

### Articulation avec les décisions réconciliées

V7.49 précise V3.3 et les propositions historiques de restrictions. ARCH-01 conserve les états individuels des missions ; la fin d'expédition n'implique pas à elle seule l'abandon de toutes les missions. ARCH-02 gouverne le renouvellement admissible entre expéditions et interdit les renouvellements artificiels ; ARCH-03 gouverne la nouvelle configuration. V7.45 exclut la poursuite et les nouveaux tirages artificiels. V8.3 impose la cohérence transactionnelle et la reprise exactement une fois des conséquences confirmées. Ces articulations sont des déductions documentaires, non des arbitrages nouveaux. La synthèse historique V7.50 contient encore l'ancien renouvellement par nouvelle mission, remplacé par ARCH-02 ; ne pas la réintroduire intégralement comme norme. Le traitement précis des héros immobilisés, capturés ou séparés, les conditions de sauvetage et les modalités d'interface restent à arbitrer ; aucune mort automatique ni extraction universelle déduite. Prévoir vérification de la transaction de retour et interruptions à chaque étape durable conformément à V8.3, sans système de sauvegarde parallèle. Aucun test runtime exécuté ni code modifié.


---

## ARCH-04 — Devenir hybride contextuel des héros abandonnés (25 novembre 2026)

**Accord explicite acquis ; transcription normative incomplète.** « Pour LITD 1, je valide explicitement l'option C de l'arbitrage ARCH-04 concernant le devenir hybride contextuel des héros abandonnés, avec les dix-huit règles complémentaires proposées. Enregistre cette décision et réconcilie les systèmes concernés. »

Le texte exact des dix-huit règles n'a pas été retrouvé. Ne pas les reconstruire ni promouvoir une proposition de remplacement comme règle approuvée. Réconciliation détaillée suspendue jusqu'à récupération du texte. Dépendances à contrôler : V7.49 (retour, héros immobilisés/capturés/séparés, absence de mort automatique), retraite en combat, captivité, mort définitive, devenir des corps et équipements, persistance du monde, missions personnelles et V8.3 (transactions et reprise). Ces dépendances constituent un périmètre d'audit, non de nouvelles règles. Les règles existantes compatibles restent applicables. Aucun code ni test runtime modifié.


---

## ARCH-04 — Nouvelle formulation normative (25 novembre 2026)

**VALIDÉ EN CONCEPTION — option C.** Accord explicite : « Pour LITD 1, je valide explicitement la nouvelle formulation de l'arbitrage ARCH-04, option C, concernant le devenir hybride contextuel des héros abandonnés, avec les dix-huit règles complémentaires présentées. Enregistre le texte intégral et réconcilie les systèmes concernés. »

Cette formulation remplace le contenu normatif introuvable de l'accord précédent, conservé ci-dessus pour traçabilité. Le blocage de transcription est levé pour cette nouvelle formulation.

### Abandon et extraction

1. Un héros vivant abandonné n'est pas automatiquement considéré comme mort.
2. Le joueur peut tenter de libérer, secourir ou transporter un héros lorsque la situation le permet.
3. L'abandon volontaire nécessite une confirmation explicite présentant les risques connus.
4. Les possibilités de sauvetage dépendent de l'état physique du héros, des capacités de ses compagnons et de l'environnement.
5. Le retour immédiat au refuge ne permet pas d'extraire automatiquement un héros inaccessible.

### Devenir du héros

6. Le devenir du héros dépend de ses blessures, de son environnement, des ennemis présents et des circonstances de son abandon.
7. Un héros abandonné peut survivre, être capturé, demeurer introuvable, parvenir à s'échapper ou mourir.
8. Les ennemis peuvent capturer un héros uniquement si leur nature, leurs capacités et leurs motivations le permettent.
9. Le devenir d'un héros peut évoluer avec le temps du jeu et les événements du monde.
10. Un héros dont la mort définitive est confirmée ne peut jamais redevenir un héros jouable.

### Sauvetage et récupération

11. Un héros vivant abandonné ou capturé peut faire l'objet d'une mission de sauvetage lorsque le contexte le permet.
12. La réussite d'un sauvetage n'est jamais garantie.
13. Les renseignements, témoignages et traces peuvent aider à retrouver un héros disparu.
14. L'équipement du héros reste soumis aux règles de possession, de pillage et de récupération, sans transfert automatique au refuge.
15. Un héros récupéré conserve son identité, sa progression personnelle et les conséquences réellement subies pendant son absence.

### Persistance et sauvegarde

16. Le devenir des héros abandonnés persiste entre les expéditions, malgré la génération de nouvelles cartes.
17. Les simples déplacements, changements de mission et rechargements de sauvegarde ne permettent pas de modifier artificiellement un résultat confirmé.
18. Chaque transition importante concernant le héros, son équipement et son état est enregistrée conformément aux règles transactionnelles V8.3, sans duplication ni résurrection interdite.

### Réconciliation documentaire

- V7.49 et V3.3 : traitement explicite avant extraction, confirmation de l'abandon volontaire, absence de mort automatique et absence d'extraction universelle. Retraite en combat distincte ; coûts et conditions tactiques non redéfinis.
- ARCH-01 : missions de sauvetage soumises aux règles de compatibilité ; progression des missions distincte du devenir du héros.
- ARCH-02/03, V7.38/43 : nouvelle carte et renouvellement admissible ne réinitialisent pas le sort du héros ; respecter les contraintes de validité et les conséquences persistantes.
- V7.27/30 : renseignements et traces soumis à leur fiabilité contextuelle.
- V8.1/2 : identité et progression personnelle du héros vivant récupéré conservées ; aucune résurrection jouable après mort définitive. Les règles de succession et missions personnelles restent applicables ; absence ou captivité ne vaut pas preuve de décès. Cas de succession avec héros absent à vérifier séparément.
- Corps et équipements : les règles historiques de pillage et récupération restent applicables selon leur statut de validation ; ne pas assimiler un vivant abandonné à un cadavre. Aucun transfert automatique, aucune duplication.
- Capture : distinguer captivité des héros et capture de créatures pour recrutement ; ne pas appliquer automatiquement les règles de recrutement aux héros capturés.
- V8.3 : enregistrer les transitions et conséquences interdépendantes de manière atomique ; reprise des résultats confirmés exactement une fois, sans nouveau tirage.

Ces articulations sont des déductions des règles validées, pas des arbitrages supplémentaires. Probabilités de survie, délais de captivité, fréquence des missions de sauvetage, conditions précises de transport, comportements par espèce et conséquences psychologiques restent ouverts. Aucun code ni test runtime modifié. La réconciliation exhaustive des contrats et des implémentations reste à effectuer.


---

## ARCH-05 — Exclusivité de la fuite volontaire des Némésis (25 novembre 2026)

**VALIDÉ EN CONCEPTION.** Accords directs successifs : « Pas de fuite des ennemis » puis, en réponse à la question sur l'exception Némésis, « seul les némésis peuvent fuir ».

Seuls les ennemis possédant le statut Némésis peuvent volontairement fuir un combat. La fuite n'est pas systématique. Les ennemis ordinaires, élites et mini-boss sans ce statut ne peuvent pas fuir. La correction du 18 novembre autorisant la fuite des catégories non Némésis est remplacée sur ce point. Le cas des Némésis devenus boss établis et l'exception de transformation restent à clarifier explicitement : l'exclusivité est une condition nécessaire, pas une autorisation universelle de fuite pour tous les rangs Némésis.

Réconciliation documentaire : l'exclusivité de V7.12 et V7.41 est confirmée ; les clauses compatibles de V7.51, V7.58 et V7.64 distinguant évasion de contention et fuite volontaire sont préservées. Les dix règles historiques de V7.41 et les exceptions de fuite immédiate doivent être rapprochées des validations originales avant consolidation détaillée. Aucun des dix-huit nouveaux énoncés ARCH-05 proposés ni des sous-arbitrages ARCH-05.1 à 05.6 n'est réputé approuvé par cette décision. La retraite des héros, les déplacements tactiques et l'évasion de contention ne sont pas redéfinis. Aucun changement moteur ni test runtime.

### ARCH-05 — Restriction des boss établis (25 novembre 2026)

**VALIDÉ EN CONCEPTION : option B.** L'utilisateur répond « oui » à la recommandation explicitement sélectionnée : un Némésis perd sa capacité de fuite lorsqu'il devient définitivement un boss. Seuls les Némésis non devenus boss établis sont éligibles à la fuite volontaire, sous conditions. Les boss principaux et émergents établis ne fuient pas. L'exception historique de transformation ne peut concerner qu'un Némésis avant son établissement définitif comme boss ; ses modalités précises ne sont pas nouvellement validées. Cette décision lève l'incertitude sur les boss établis dans ARCH-05. Aucun changement moteur ni test runtime.


### ARCH-05 — Modalités hybrides de fuite et réconciliation V7.41 (25 novembre 2026)

**VALIDÉ EN CONCEPTION : option C.** Accord direct : « Pour LITD 1, je valide explicitement l'option C concernant les modalités de fuite des Némésis dans ARCH-05. Réconcilie les règles V7.41 en conséquence. »

La fuite ordinaire est annoncée et interruptible. Certaines capacités spécifiques permettent une fuite immédiate, à condition que cette possibilité soit cohérente avec la nature du Némésis et explicitement définie dans ses capacités. Seuls les Némésis non devenus boss établis sont éligibles. Aucune disparition arbitraire.

#### V7.41 — Transcription historique conservée pour traçabilité

Source : commit f558dbf08872128f1c22fb8764a9d954ad877c37. Le registre historique qualifie les dix règles de validées ; les messages originaux n'ont pas été indépendamment retrouvés. Les clauses 3 et 4 sont désormais réconciliées par l'accord direct ci-dessus ; les autres clauses sont conservées sans nouvelle prétention de validation indépendante.

##### V7.41 — Fuite contextuelle, tactique et interruptible des Némésis (23 novembre 2026)

**VALIDÉ EN CONCEPTION : option C, fuite contextuelle, tactique et interruptible des Némésis, avec les dix règles complémentaires explicitement approuvées.** La décision combine état physique, tempérament, circonstances du combat et possibilités réelles de retraite. Le joueur dispose d'une fenêtre de réaction tactique.

1. Aucune fuite automatique après la mort d'un héros.
2. Aucun seuil de santé universel.
3. Intention de fuite identifiable avant exécution.
4. Interruption possible par actions compatibles.
5. Prise en compte des blessures anatomiques et capacités de déplacement.
6. Aucune disparition artificielle pour protéger le Némésis d'une défaite.
7. Limitation des tentatives répétitives.
8. Conservation des blessures, équipements et souvenirs après fuite, sous réserve de leur évolution ultérieure.
9. Recherche du fugitif via reconnaissance et renseignements déjà validés.
10. Résultat enregistré dans la sauvegarde persistante, sans nouveau tirage au rechargement.

Préserver V7.12 et la fuite volontaire réservée aux Némésis. Coûts en points d'action, délais, seuils et mécanismes précis de limitation à déterminer lors des essais. Validation documentaire uniquement, aucun développement ni test en jeu.

#### Préséance normative ARCH-05 sur V7.41

- Règle 3 : intention identifiable avant exécution pour la fuite ordinaire ; exception pour les capacités spécifiques de fuite immédiate explicitement définies.
- Règle 4 : interruption possible par actions compatibles pour la fuite ordinaire ; la fuite immédiate ne garantit pas une fenêtre préalable de réaction. Les interactions précises avec les réactions de combat restent à définir.
- Règles 1, 2, 5 à 10 : conservées sans changement de formulation.
- V7.12 : préserver la crédibilité et la limitation des fuites répétitives.
- V7.51, V7.58, V7.64 : maintenir la distinction entre fuite volontaire et rupture de contention ; aucune fuite volontaire pour les non-Némésis.
- V8.3 : persistance des résultats confirmés sans nouveau tirage.
- Les modalités de transformation en boss, coûts en PA, seuils, délais, capacités admissibles et limites de répétition restent ouverts. Aucun des dix-huit énoncés ARCH-05 précédemment proposés n'est globalement approuvé par cet accord. Aucun changement moteur ni test runtime.



---

## ARCH-06 — Acquisition et évolution du statut Némésis (25 novembre 2026)

**VALIDÉ EN CONCEPTION : option C et vingt règles complémentaires.** Accord direct : « Pour LITD 1, je valide explicitement l'option C de l'arbitrage ARCH-06 concernant l'acquisition et l'évolution du statut Némésis, avec les vingt règles complémentaires proposées. Enregistre le texte intégral et réconcilie les systèmes concernés. »

### Acquisition du statut Némésis

1. Seule la mort définitive d'un héros attribuable à un ennemi permet à celui-ci d'acquérir le statut Némésis.
2. L'acquisition du statut est automatique lorsque cette condition est remplie.
3. Une blessure, une mutilation, une capture ou une victoire non létale ne suffit pas à créer un Némésis.
4. La récupération d'un équipement, quelle que soit sa rareté, ne confère pas le statut Némésis.
5. La mort d'un héros doit être effectivement confirmée et attribuée selon les règles de causalité du combat.

### Progression statistique

6. Le bonus initial dépend du rang de l'ennemi au moment de l'acquisition du statut.
7. Un ennemi ordinaire reçoit un bonus initial supérieur à celui d'une élite, qui reçoit elle-même un bonus supérieur à celui d'un mini-boss.
8. Chaque nouvelle mort définitive d'un héros attribuable au Némésis contribue à sa progression statistique.
9. Les gains statistiques supplémentaires sont décroissants et plafonnés.
10. Les bonus provenant des équipements restent distincts des bonus propres au statut Némésis.

### Promotions et évolution

11. Les promotions constituent une évolution distincte de la progression statistique.
12. Les morts définitives de héros peuvent contribuer aux promotions.
13. Certains exploits majeurs non létaux peuvent accélérer une promotion, sans attribuer automatiquement de bonus statistique lié aux morts de héros.
14. Une simple fuite, une blessure ordinaire ou la survie à un combat ne constitue pas un exploit majeur.
15. Un Némésis conserve au minimum son rang d'origine et peut évoluer jusqu'au rang de boss émergent.
16. Les promotions peuvent modifier son apparence, ses capacités, son comportement et son influence territoriale, selon sa nature.

### Persistance et cohérence

17. Une promotion ne provoque aucune guérison intégrale automatique et ne supprime pas arbitrairement les faiblesses anatomiques.
18. Le Némésis conserve son identité, ses souvenirs, ses victimes, ses promotions et ses bonus après un Game Over.
19. Un Némésis définitivement mort ne peut pas réapparaître artificiellement pour maintenir la difficulté.
20. L'acquisition du statut, les gains, les promotions et leurs conséquences sont enregistrés conformément aux règles transactionnelles V8.3, sans duplication ni nouveau tirage au rechargement.

### Réconciliation documentaire et préséance

- Le déclenchement historique par « exploits majeurs » est remplacé par les règles 1 à 5 pour l'acquisition du statut. Les exploits non létaux ne concernent que les promotions après acquisition, selon les règles 13 et 14.
- V7.44 : distinguer bonus statistiques et promotions ; conserver les clauses compatibles. La restriction historique sur les blessures ne doit pas être interprétée comme excluant tout exploit non létal majeur des promotions. La liste des exploits admissibles reste ouverte.
- V7.34 : la persistance après Game Over est confirmée par la règle 18 ; aucun bonus supplémentaire pour le simple Game Over, selon la règle historique compatible, dont la validation originale reste à vérifier.
- V7.35/37 : séparer pillage, bonus d'équipement et acquisition du statut ; préserver les invariants d'identité et de non-duplication.
- V7.39 : préserver la mobilité territoriale contextuelle ; aucune nouvelle règle de déplacement.
- ARCH-04 : abandon, disparition ou captivité ne valent pas mort définitive confirmée.
- ARCH-05/V7.41 : la fuite est réservée aux Némésis non devenus boss établis ; aucune progression pour simple fuite. Une promotion ne permet pas de contourner les restrictions de fuite.
- V8.3 : acquisition, attribution causale, gains et promotions interdépendants soumis aux transactions confirmées exactement une fois.
- Capture/recrutement : la garantie historique V7.60 ne tranche pas à elle seule l'éligibilité des Némésis ou des boss émergents. Ne pas déduire de nouvelle restriction ou autorisation de recrutement d'ARCH-06.

Ces articulations constituent une réconciliation documentaire, non de nouveaux arbitrages. Les exemples d'exploits non létaux ne sont pas validés individuellement. Attribution des morts indirectes, bonus initiaux des rangs non spécifiés, valeurs, seuils, plafonds, conditions exactes des promotions et recrutement des Némésis/boss émergents restent ouverts. Aucun code ni test runtime modifié ; audit des contrats et implémentations restant à effectuer.


## ARCH-07 — Restrictions de recrutement en NG+ (25 novembre 2026)

**VALIDÉ EN CONCEPTION sur le principe.** Accords directs : « Non némésis et boss émergents recrutables en NG+ comme les boss » ; « Les mini boss ne sont pas recrutables avant le ng+ ». Les mini-boss, les Némésis quel que soit leur rang, les boss émergents et les cinq boss principaux ne sont recrutables qu'en NG+. Cette restriction prévaut sur toute formulation contraire. Les ennemis ordinaires et élites sans statut Némésis restent soumis aux conditions existantes. V7.60 ne garantit le recrutement que pour les captifs éligibles extraits ; ne pas contourner la restriction NG+. La possibilité de capture avant NG+ reste distincte et non arbitrée. Aucun changement moteur ni test runtime.


### ARCH-07 — Extension explicite de la restriction à la capture (25 novembre 2026)

**VALIDÉ EN CONCEPTION.** Accord direct : « La capture et le recrutement des mini-boss, Némésis et boss sont réservés au NG+. » Cette décision complète ARCH-07 : mini-boss, Némésis quel que soit leur rang, boss émergents et boss principaux ne sont ni capturables ni recrutables avant NG+. En NG+, les conditions individuelles d'éligibilité restent applicables. Les ennemis ordinaires et élites sans statut Némésis conservent les conditions existantes. Réconciliation : V7.46/V7.48/V7.64, restriction d'éligibilité avant calcul de capture ; V7.58, étapes de transport et extraction inchangées ; V7.59/V7.60/V7.69, restriction NG+ et garantie de recrutement des captifs éligibles extraits ; ARCH-06, le statut et les promotions déterminent l'application de la restriction, sans modification des règles d'acquisition. V8.3, persistance et non-duplication inchangées. Les cas particuliers (Ange, voies narratives, devenir des bonus et équipements après recrutement) restent à examiner sans présumer de nouvelles décisions. Aucun changement moteur ni test runtime.


## ARCH-08 — Adaptation des ennemis recrutés (25 novembre 2026)

**VALIDÉ EN CONCEPTION : option C et vingt règles complémentaires.** Accord direct : « Pour LITD 1, je valide explicitement l'option C de l'arbitrage ARCH-08 concernant l'adaptation des ennemis recrutés, avec les vingt règles complémentaires proposées. Enregistre le texte intégral et réconcilie les systèmes concernés. »

Le principe consiste à préserver l'identité et l'histoire de la créature recrutée, tout en adaptant ses caractéristiques à son nouveau rôle de héros jouable.

### Identité et continuité

1. La créature recrutée conserve son identité unique, son histoire et ses souvenirs.
2. Elle conserve la mémoire de ses affrontements précédents, notamment des héros qu'elle a tués.
3. Son recrutement ne crée pas une nouvelle entité indépendante de la créature d'origine.
4. Son anatomie, sa morphologie et ses particularités physiques sont conservées.
5. Son apparence conserve les évolutions acquises avant son recrutement, notamment celles résultant de ses promotions.

### Statistiques et progression

6. Les statistiques de combat ennemies sont adaptées aux règles applicables aux héros jouables.
7. Les bonus acquis en tant que Némésis ne sont pas systématiquement supprimés, mais adaptés aux contraintes d'équilibrage.
8. Les promotions obtenues avant le recrutement doivent conserver un intérêt tangible après celui-ci.
9. Les bonus provenant des équipements restent distincts des caractéristiques intrinsèques de la recrue.
10. Après son recrutement, la créature évolue selon le système de progression des héros, et non selon celui des ennemis Némésis.

### Capacités et techniques

11. Les capacités caractéristiques de la créature sont conservées lorsqu'elles sont compatibles avec le système de combat des héros.
12. Les capacités incompatibles peuvent être adaptées sans dénaturer leur identité ni leur fonction principale.
13. Les techniques des mini-boss et boss recrutés respectent les contraintes de points d'action, de rangs, de ciblage et de réactions applicables aux héros.
14. Les particularités anatomiques, résistances et vulnérabilités naturelles restent prises en compte.

### Équipements et état physique

15. Le recrutement ne provoque aucune guérison intégrale automatique.
16. Les blessures, amputations et autres conséquences physiques persistent jusqu'à leur résolution par les mécanismes appropriés.
17. Les équipements détenus par la créature restent soumis aux règles de possession et de compatibilité anatomique. Aucun objet ne peut être dupliqué lors du recrutement.

### Relations et persistance

18. La confiance, la loyauté et les caractéristiques relationnelles acquises pendant la captivité sont conservées après le recrutement.
19. La créature recrutée est soumise aux règles de mort définitive des héros.
20. La transition entre ennemi, captif et héros recruté respecte les règles transactionnelles V8.3, sans duplication, réinitialisation arbitraire ni réapparition simultanée de la créature comme ennemi.

### Réconciliation documentaire et préséance

- ARCH-06/V7.44 : distinguer historique des promotions et bonus ennemis adaptés ; après recrutement, progression des héros exclusivement. Ne pas appliquer une nouvelle acquisition de bonus Némésis au héros recruté.
- ARCH-07 : restrictions de capture et recrutement NG+ inchangées pour mini-boss, Némésis et boss.
- V7.34/V7.39 : conserver identité et souvenirs ; la transition de rôle exclut la présence simultanée hostile et alliée.
- V7.35/V7.37 : possession, compatibilité anatomique et unicité des équipements préservées ; devenir précis des équipements incompatibles et trophées reste ouvert.
- V7.58/V7.60 : capture, transport, extraction et garantie de recrutement éligible inchangés.
- V7.67 : anatomie et morphologie conservées ; techniques adaptées aux contraintes des héros, sans trancher les paramètres encore ouverts.
- V7.69 : caractéristiques relationnelles conservées, sans fixer les réactions psychologiques détaillées.
- V8.1/V8.2 : progression et mort définitive des héros applicables après recrutement ; ne pas déduire un niveau initial ni une règle de succession particulière non validée.
- V8.3 : transition cohérente et unique, sans duplication des entités, objets, bonus ou crédits.
- Les hypothèses historiques de copie brute des statistiques ou de réinitialisation intégrale ne sont pas retenues. Les règles V7.84 et suivantes dont la validation est contestée ne sont pas réhabilitées par cette décision.

### Paramètres et arbitrages ouverts

Niveau initial de la créature recrutée ; coefficients de conversion des statistiques et des bonus Némésis ; nombre de techniques conservées ou adaptées ; possibilité de conserver le titre Némésis comme distinction historique ; conséquences psychologiques du recrutement d'un ancien adversaire meurtrier ; mécanismes empêchant l'exploitation volontaire des morts de héros pour renforcer une future recrue. Cas de l'Ange et devenir précis des équipements capturés restent ouverts. Aucun barème numérique validé. Réconciliation documentaire uniquement ; aucun changement moteur, test runtime ou fusion.


## ARCH-09 — Devenir des équipements des ennemis capturés (25 novembre 2026)

**VALIDÉ EN CONCEPTION : option C et vingt règles complémentaires.** Accord direct : « Pour LITD 1, je valide explicitement l'option C de l'arbitrage ARCH-09 concernant le devenir des équipements des ennemis capturés, avec les vingt règles complémentaires proposées. Enregistre le texte intégral et réconcilie les systèmes concernés. »

Le principe consiste à permettre au joueur de récupérer les équipements détenus par les ennemis capturés, indépendamment de leur recrutement, tout en respectant les contraintes physiques, anatomiques et logistiques.

### Capture et désarmement

1. La capture d'un ennemi n'entraîne pas automatiquement le transfert de ses équipements dans l'inventaire du joueur.
2. Le joueur peut désarmer un ennemi capturé lorsque les conditions de sécurité et d'accessibilité le permettent.
3. Les équipements amovibles peuvent être récupérés indépendamment du recrutement de leur détenteur.
4. Les éléments constitutifs de l'anatomie d'une créature ne sont pas considérés comme des équipements amovibles.
5. Les équipements qui participent au maintien en vie, au fonctionnement ou à la contention d'une créature ne peuvent être retirés sans prendre en compte les conséquences de cette action.

### Possession et récupération

6. Chaque équipement persistant conserve son identifiant unique, son état et son historique de possession.
7. Les équipements pillés sur des héros morts peuvent être récupérés auprès de leur nouveau détenteur.
8. Les objets légendaires uniques restent indestructibles et peuvent être récupérés sans nécessiter obligatoirement la mort de leur détenteur.
9. Les trophées conservés par les Némésis peuvent être récupérés lorsqu'ils constituent des objets physiquement accessibles.
10. Les équipements effectivement récupérés sont soumis aux contraintes normales d'inventaire et de transport.

### Transport et détention

11. Les équipements non récupérés restent associés à la créature, sauf événement justifiant un changement de possession.
12. L'évasion, la libération ou la perte d'un captif ne provoque pas la disparition des équipements qui lui ont déjà été retirés.
13. Les équipements encore détenus par un captif perdu ou évadé suivent les règles contextuelles de possession et de persistance.
14. L'arrivée au refuge permet de gérer les équipements restants selon les conditions de sécurité et d'accessibilité, sans transfert automatique au coffre de la Guilde.

### Recrutement et utilisation

15. Une créature recrutée conserve les équipements compatibles qu'elle détient encore au moment de son intégration.
16. Après recrutement, le joueur peut modifier les équipements de la créature selon les règles applicables aux héros et ses particularités anatomiques.
17. Les équipements incompatibles mais physiquement récupérables peuvent être transférés dans l'inventaire sans être détruits ni dupliqués.
18. Les bonus provenant des équipements restent distincts des statistiques intrinsèques, des promotions et des bonus Némésis adaptés conformément à ARCH-08.

### Persistance et intégrité

19. Les changements de possession, l'état des équipements et les conséquences de leur retrait persistent entre les expéditions et après un Game Over.
20. Toute récupération, confiscation, restitution ou modification de possession respecte les règles transactionnelles V8.3, sans duplication, perte artificielle ni nouveau tirage au rechargement.

### Réconciliation documentaire et préséance

- ARCH-04/V7.35 : les équipements des héros abandonnés ou morts suivent leur possession réelle ; récupération auprès du détenteur sans transfert automatique au refuge. Le devenir contextuel des dépouilles reste distinct.
- ARCH-06/V7.37 : distinguer bonus intrinsèques, promotions et propriétés réellement utilisables des équipements ; trophées accessibles récupérables, identité et historique des objets préservés.
- ARCH-07 : aucune dérogation aux restrictions de capture et recrutement en NG+.
- ARCH-08, notamment règles 9 et 17 : préciser le devenir des objets incompatibles et trophées ; conserver les équipements compatibles non retirés ; aucune duplication.
- V7.58 : distinguer capture, sécurisation, récupération, transport et extraction ; les objets déjà retirés ne suivent plus automatiquement le captif ; leur devenir reste soumis aux règles ordinaires de possession, y compris après Game Over.
- V7.60/V7.69 : la confiscation ne doit pas contourner la garantie de recrutement du captif éligible extrait ; conséquences relationnelles à préciser, sans réintroduire un refus définitif contraire à V7.60.
- V8.3 : enregistrer de manière cohérente les transferts, l'état des objets et les conséquences du retrait, sans duplication ni nouveau tirage.
- Les exemples illustratifs ne valident aucun nouvel équipement ni aucune créature. L'indestructibilité des légendaires ne signifie pas immunité aux dommages ni récupération automatique.

### Paramètres ouverts

Coûts en points d'action du désarmement, modalités de fouille, risques du retrait, conséquences sur confiance et loyauté, modalités de retrait chirurgical des équipements intégrés. Aucun barème numérique validé. Réconciliation documentaire uniquement ; aucun changement moteur, test runtime ou fusion.


## ARCH-10 — Réintégration de V7.35 (25 novembre 2026)

**VALIDÉ EN CONCEPTION.** Accord direct : « Pour LITD 1, je confirme explicitement l'option C de V7.35 et ses dix règles historiques intégrales. Réintègre cette section au document maître dans ARCH-10 et réconcilie les systèmes concernés. »

Source historique : commit f558dbf08872128f1c22fb8764a9d954ad877c37, section V7.35 reproduite intégralement ci-dessous. La confirmation du 25 novembre établit la validation explicite actuelle, indépendamment de la preuve de l'accord original.

## V7.35 — Évolution contextuelle des corps et équipements (23 novembre 2026)

**VALIDÉ EN CONCEPTION : option C, évolution contextuelle sous contraintes des corps et équipements, avec les dix règles complémentaires explicitement approuvées.** Le devenir des dépouilles dépend du lieu, des créatures présentes, de l'environnement et des événements depuis la mort : conservation, pillage, disparition ou réanimation hostile selon le contexte.

1. Le devenir des corps persiste après Game Over.
2. Aucun transfert automatique des équipements au coffre de la Guilde.
3. La recomposition procédurale ne supprime pas arbitrairement les dépouilles.
4. Les ennemis peuvent piller selon leur nature et leur comportement.
5. La réanimation nécessite un contexte compatible avec l'univers.
6. Un héros réanimé hostile reste définitivement mort comme héros recrutable.
7. Aucune duplication d'équipement par récupération.
8. Les objets légendaires uniques conservent leur caractère indestructible déjà validé.
9. Les simples allers-retours ne modifient pas artificiellement le devenir d'un corps.
10. La disparition d'une dépouille n'implique pas nécessairement la destruction de tous ses équipements.

Délais, probabilités et utilisation des équipements pillés par les Némésis restent à arbitrer. Exemples de lieux indicatifs uniquement. Préserver la mort définitive et les invariants de sauvegarde V8.3. Validation documentaire uniquement, aucun développement ni test en jeu.


---

### Réconciliation documentaire ARCH-10

- ARCH-02/ARCH-03, V7.38/V7.43 : renouvellement et transformations des cartes compatibles avec le devenir persistant des dépouilles ; aucune suppression arbitraire ni nouveau tirage par simple aller-retour.
- ARCH-04 : distinguer héros vivant abandonné, décès définitif confirmé et dépouille ; les règles de sauvetage du vivant ne constituent pas une résurrection.
- ARCH-06 : le pillage et la possession d'un équipement ne confèrent pas le statut Némésis ; attribution des morts indirectes encore ouverte.
- ARCH-07/ARCH-08 : la réanimation hostile ne rend pas le héros mort recrutable, même en NG+ ; ne pas contourner la mort définitive par adaptation de recrue.
- ARCH-09/V7.37 : récupération et utilisation des équipements selon leur détenteur réel, leur accessibilité et leur compatibilité ; les règles ARCH-09 complètent les questions historiques de récupération. Aucun transfert automatique, aucune duplication ; indestructibilité des légendaires distincte de leur état ou accessibilité.
- V8.1/V8.3 : préserver mort définitive, identité, conséquences et possession ; enregistrer les transitions de dépouille et d'équipement conformément aux invariants transactionnels, sans réapparition artificielle ni recalcul d'un résultat confirmé.
- Délais, probabilités, conditions précises de réanimation et paramètres de pillage restent ouverts ; aucun nouveau barème ni exemple de bestiaire validé. Les contrats CT-0269 à CT-0278 restent à auditer et tester. Réconciliation documentaire uniquement ; aucun changement moteur, test runtime ni fusion.


## ARCH-11 — Réintégration de V7.39 (25 novembre 2026)

**VALIDÉ EN CONCEPTION.** Accord direct : « Pour LITD 1, je confirme explicitement l'option C de V7.39, ses dix règles historiques intégrales, les six comportements territoriaux et la simulation événementielle. Réintègre cette section au document maître dans ARCH-11 et réconcilie les systèmes concernés. »

Source historique : commit f558dbf08872128f1c22fb8764a9d954ad877c37. Section reproduite intégralement ; la confirmation actuelle établit la validation explicite indépendamment de la preuve de l'accord original.

## V7.39 — Mobilité territoriale contextuelle des Némésis (23 novembre 2026)

**VALIDÉ EN CONCEPTION : option C, mobilité territoriale contextuelle des Némésis, dix règles complémentaires et simulation événementielle explicitement approuvées.** Les déplacements dépendent de la nature, des capacités, du comportement et des événements du monde. Comportements possibles : sédentaire, territorial, migrateur, conquérant, fugitif, chasseur, combinables selon la créature.

1. Territoire d'origine enregistré pour chaque Némésis.
2. Déplacements compatibles avec capacités physiques et habitats.
3. Sédentarité complète possible.
4. Migration justifiée écologiquement, comportementalement ou narrativement.
5. Aucun déplacement arbitraire dû uniquement à la régénération des cartes.
6. Recherche par renseignements, témoignages et traces.
7. Équipements transportés suivant leur détenteur.
8. Identité, souvenirs, grade et puissance conservés.
9. Aucune présence simultanée dans plusieurs lieux.
10. Aucun Némésis lié à un objectif obligatoire définitivement inaccessible du fait d'une migration.

Simulation événementielle des déplacements plutôt que simulation permanente de toutes les créatures. Exemples de biomes et itinéraires indicatifs. Préserver la stabilité intra-expédition, la persistance et les invariants de sauvegarde. Paramètres, déclencheurs et tests restent à définir. Validation documentaire uniquement, aucun développement ni test en jeu.


---

### Réconciliation documentaire ARCH-11

- ARCH-01/V7.38 : préserver l'accessibilité des objectifs obligatoires malgré les migrations, sans imposer de mécanisme de déplacement non validé.
- ARCH-02/ARCH-03/V7.43 : renouvellement procédural et transformations contextuelles ne constituent pas à eux seuls une justification de migration ; préserver la stabilité intra-expédition.
- ARCH-05/V7.41 : distinguer fuite volontaire en combat, migration territoriale et rupture de contention ; le comportement territorial fugitif ne crée aucune dérogation aux restrictions de fuite en combat.
- ARCH-06 : conserver identité, souvenirs, rang, promotions et bonus lors des déplacements ; aucune réapparition d'un Némésis définitivement mort.
- ARCH-07/ARCH-08 : restrictions NG+ inchangées ; aucune présence simultanée hostile et alliée après recrutement ; adaptation des caractéristiques selon ARCH-08.
- ARCH-09/ARCH-10/V7.37 : les équipements suivent leur détenteur réel, sans duplication ni transfert automatique ; les objets déjà retirés ne suivent pas le captif.
- V7.27/V7.30 : recherche par renseignements, témoignages et traces, avec distinction entre informations durables et localisation susceptible d'évoluer.
- V8.3 : transitions territoriales persistantes, identité unique et absence de nouveau tirage des résultats confirmés au rechargement.
- Simulation événementielle confirmée, sans imposer une simulation permanente de toutes les créatures. Paramètres, déclencheurs, distances, fréquences, itinéraires et tests restent ouverts. Aucun exemple de biome ni barème numérique nouvellement validé. Contrats CT-0289 à CT-0298 à auditer et tester. Réconciliation documentaire uniquement ; aucun changement moteur, test runtime ni fusion.


## Index de préséance normative — ARCH-03, ARCH-04 et ARCH-07

Clarification documentaire des décisions déjà validées, sans nouvel arbitrage ni suppression des sources historiques.

- ARCH-03 : la décision explicitement validée fait autorité. Les sections historiques V7.19 et V7.24 sont conservées comme provenance ; leur validation indépendante reste à confirmer. Aucune disposition non confirmée ne devient normative par transitivité.
- ARCH-04 : la section « Nouvelle formulation normative » et ses dix-huit règles explicitement validées font autorité. La première transcription incomplète est conservée uniquement pour traçabilité et ne constitue pas une spécification concurrente.
- ARCH-07 : l'extension explicite de la restriction à la capture prévaut sur la formulation antérieure laissant la capture avant NG+ ouverte. Capture et recrutement des mini-boss, Némésis et boss sont réservés au NG+, sous réserve des conditions individuelles d'éligibilité. Les autres dispositions compatibles restent inchangées.

Les textes historiques sont conservés intégralement. Aucun changement moteur ni validation runtime.


---

## ARCH-12 — Attribution des morts indirectes et acquisition du statut Némésis

**Validation explicite : 25 novembre 2026. Option C : responsabilité causale directe et indirecte. Statut : validé en conception, non testé en jeu.**

### Responsabilité et attribution

**Règle 01 — Unicité du responsable**

Une mort définitive ne peut attribuer le statut Némésis qu'à un seul ennemi. Plusieurs ennemis peuvent néanmoins être enregistrés comme contributeurs.

**Règle 02 — Primauté de la causalité**

La responsabilité de la mort prévaut sur la quantité totale de dégâts infligés.

**Règle 03 — Traçabilité des afflictions**

Chaque affliction conserve l'identité de son responsable, son origine et ses éventuelles transmissions.

**Règle 04 — Afflictions cumulées**

Lorsque plusieurs ennemis appliquent une même affliction, leurs contributions respectives restent identifiables.

**Règle 05 — Transmission des afflictions**

Une affliction propagée conserve sa chaîne de causalité. Une intervention indépendante peut toutefois modifier l'attribution finale.

### Pièges, invocations et environnement

**Règle 06 — Pièges installés**

Un ennemi peut devenir Némésis grâce à un piège qu'il a installé, même en son absence.

**Règle 07 — Pièges déclenchés**

Un ennemi déclenchant volontairement un piège pour tuer un héros peut être reconnu comme responsable principal, même s'il n'en est pas l'installateur.

**Règle 08 — Invocations contrôlées**

La mort provoquée par une invocation contrôlée est attribuée à son maître.

**Règle 09 — Invocations autonomes**

Une invocation devenue indépendante peut être reconnue comme responsable si elle possède les caractéristiques nécessaires à l'acquisition du statut Némésis.

**Règle 10 — Utilisation de l'environnement**

Un ennemi utilisant volontairement le décor, le feu, le vide ou un autre danger environnemental pour tuer un héros peut acquérir le statut Némésis.

### Réactions en chaîne et temporalité

**Règle 11 — Déplacements forcés**

Une poussée, une projection ou une traction entraînant une mort définitive engage la responsabilité de son auteur.

**Règle 12 — Réactions en chaîne**

Le système conserve les relations causales entre les événements successifs jusqu'à la résolution de la mort.

**Règle 13 — Intervention déterminante**

Lorsqu'un autre ennemi intervient de manière indépendante et déterminante dans une chaîne causale, il peut devenir le responsable principal.

**Règle 14 — Mort différée**

La fin d'un affrontement ne supprime pas automatiquement la responsabilité d'un ennemi.

**Règle 15 — Rupture de causalité**

Une guérison complète de l'affliction concernée, sa neutralisation ou une nouvelle cause mortelle indépendante peut interrompre la responsabilité initiale.

### Persistance et cohérence narrative

**Règle 16 — Absence de responsable identifiable**

Aucun Némésis artificiel ne doit être créé lorsque la responsabilité ne peut être établie.

**Règle 17 — Responsable déjà mort**

Un ennemi décédé peut être reconnu à titre posthume comme Némésis si une conséquence persistante de ses actions provoque ultérieurement la mort définitive d'un héros.

**Règle 18 — Némésis préexistant**

Un ennemi déjà Némésis conserve son statut. Toute nouvelle mort définitive dont il est responsable enrichit son historique, sans créer de doublon.

**Règle 19 — Conservation dans les Archives**

Les Archives conservent le héros décédé, la cause de sa mort, son responsable et les circonstances pertinentes.

L'index conversationnel accessible rapporte le 16 novembre 2026 qu'un Némésis est affiché avec son nom rouge dans les Archives après sa mort; un autre extrait rapporte la demande d'une tête de mort rouge à côté du nom. Cet index est un résumé, pas le verbatim complet de la conversation. La règle 19 d'ARCH-12 formalise explicitement la conservation du nom rouge et de la tête de mort rouge dans les Archives après la mort du Némésis. La validation de cet ensemble est rapportée dans les sources versionnées du dépôt; faute du transcript brut de validation, sa conformité mot pour mot à la conversation ne peut pas être certifiée.

**Règle 20 — Résolution déterministe**

À situation identique et données identiques, le système doit produire la même attribution. Aucun choix aléatoire ne doit départager les responsabilités.

### Réconciliation documentaire et limites

- Le déclenchement historique par mort définitive est conservé ; ARCH-12 précise l'attribution indirecte, sans modifier les autres exploits majeurs, promotions, fuites ou paramètres de bonus.
- Les invariants V8.3 de causalité persistante, absence de double attribution, journal durable et reprise sans resimulation s'appliquent à la résolution de la mort et à son inscription aux Archives.
- La reconnaissance posthume aux Archives doit être distinguée des crédits personnels posthumes interdits par V8.3. ARCH-12.2 exclut les bonus et promotions posthumes ; aucune résurrection ni récompense nouvelle n'est autorisée par cet addendum.
- Afflictions, pièges, invocations, combat, simulation du monde, sauvegardes, Archives et Némésis doivent partager la provenance causale. Aucun nouveau système parallèle n'est validé.
- Capture et recrutement : confronter ARCH-08 et ARCH-09 avant de fixer les effets d'un changement d'allégeance ou de propriétaire ; ne pas inventer leurs textes historiques.
- ARCH-10 et ARCH-11 : confronter les textes intégraux avant de déclarer la réconciliation exhaustive. Les sections ARCH-01 à ARCH-11 sont présentes dans main ; leur conformité exhaustive aux validations originales reste à certifier.
- Cas de contrôle à préparer : poison différé, afflictions concurrentes, piège à installateur distinct du déclencheur, invocation contrôlée/autonome, changement de maître, chute forcée, chaîne multi-ennemis, guérison, mort environnementale autonome, responsable décédé, Némésis existant, changement d'allégeance, sauvegarde/reprise et déterminisme. Réserve historique conservée : « Les égalités causales non résolues restent à préciser, sans choix arbitraire. » Cette question est résolue en conception par ARCH-12.4 : contributeurs multiples possibles, sans priorité automatique, et zéro ou un responsable principal. La méthode technique de comparaison des contributions reste ouverte.
- Réserve historique conservée : « intégration documentaire proposée ». Après fusion des PR #649, #650 et #651, l’intégration documentaire d’ARCH-12 et des sous-arbitrages est constatée dans `main` au commit `154a80717a78fcd3d3bb02af445429be1524cc01`. Statut actuel : décisions validées en conception ; aucune implémentation technique ni validation runtime ou fonctionnelle attestée. La matrice de traçabilité des 80 règles et les 70 scénarios préparatoires (non exécutés) figurent dans `docs/qa/ARCH12_TRACEABILITY_AND_SCENARIOS_2026-11-26.md`.



## ARCH-12.1 — Responsabilité après recrutement

**VALIDÉ EN CONCEPTION — option C : responsabilité historique sans progression hostile.** Accord explicite du 25 novembre 2026 sur le texte de validation sélectionné et les vingt règles des deux sous-arbitrages.

1. Le recrutement n'efface aucune responsabilité antérieure.
2. Les effets différés conservent leur auteur d'origine.
3. Le changement d'allégeance ne rompt pas automatiquement la chaîne causale.
4. Une mort définitive résultant d'une ancienne action hostile reste attribuée à son responsable.
5. Cette mort est enregistrée dans les Archives et dans l'historique de la recrue.
6. Aucun nouveau bonus Némésis n'est accordé après le recrutement.
7. Aucune promotion hostile ne peut être déclenchée après le recrutement.
8. Les bonus acquis avant le recrutement restent soumis aux règles d'adaptation d'ARCH-08.
9. La recrue conserve son identité unique.
10. Aucun recrutement ne doit permettre de contourner les règles de responsabilité ou de générer artificiellement des bonus.

## ARCH-12.2 — Reconnaissance posthume

**VALIDÉ EN CONCEPTION — option C : reconnaissance exclusivement historique.**

1. Un ennemi décédé peut acquérir le statut Némésis à titre posthume.
2. La mort définitive du héros doit lui être causalement attribuable.
3. Les Archives enregistrent cette reconnaissance et ses circonstances.
4. Les statistiques de l'ennemi restent figées à leur état au moment de sa mort.
5. Aucun bonus statistique posthume n'est accordé.
6. Aucune promotion posthume n'est possible.
7. Cette reconnaissance ne provoque aucune résurrection ni réapparition.
8. Un Némésis déjà décédé peut voir la liste de ses victimes complétée.
9. Aucune nouvelle récompense ne découle automatiquement de cette reconnaissance.
10. L'enregistrement respecte les invariants de sauvegarde V8.3, sans duplication.

### Réconciliation documentaire des sous-arbitrages

- ARCH-01/02/03/04 : persistance des conséquences, état partagé, stabilité des cartes et distinction entre absence et mort confirmée.
- ARCH-05 : aucune modification des restrictions de fuite volontaire ; seuls les Némésis non devenus boss établis sont éligibles sous conditions.
- ARCH-06 : les gains et promotions hostiles restent applicables aux ennemis vivants éligibles ; les exceptions explicitement validées ARCH-12.1/12.2 prévalent après recrutement ou décès.
- ARCH-07/08 : restrictions NG+ inchangées, identité unique et progression des héros après recrutement ; responsabilité historique distincte de la progression hostile. Réserve historique conservée : « Le titre historique d'une recrue auparavant non Némésis reste à préciser. » Cette question de conception est résolue par ARCH-12.3 ; les autres paramètres ouverts d'ARCH-08 restent ouverts.
- ARCH-09/10/11 : possession réelle des objets, devenir des dépouilles, mobilité et simulation événementielle ne réinitialisent pas la provenance causale ; aucune duplication ni réapparition artificielle.
- V8.3 : enregistrer attribution, historique et éventuels gains admissibles exactement une fois ; aucune progression posthume.
- Ces articulations sont des déductions documentaires, non des arbitrages supplémentaires. Sources ARCH-03 à ARCH-11 : PR #647 fusionnée ; consolidation ARCH-12 fusionnée via #649. Le verbatim des vingt règles initiales ARCH-12 et la provenance du marquage rouge des Archives restent à vérifier. Aucun test runtime ni changement moteur revendiqué.


### Consolidation après fusion de la PR #647

Les sections ARCH-01 à ARCH-11 et l'index de préséance sont conservés intégralement depuis main. La PR #647 est fusionnée (3e853717070ac35e958c3f3d69bc5e73e2a7f45e). Les réserves historiques et les paramètres ouverts restent applicables. ARCH-12.1 et ARCH-12.2 précisent les exceptions de progression d'ARCH-06 sans modifier ARCH-05. Aucun changement moteur.


## ARCH-12.3 — Acquisition historique du statut Némésis après recrutement

**VALIDÉ EN CONCEPTION — option C : acquisition exclusivement historique.** Validation explicite du 25 novembre 2026.

Un ennemi recruté peut être reconnu comme Némésis pour les conséquences de ses anciennes actions hostiles, sans retrouver son statut actif d'ennemi.

| Nº | Règle | Description |
|---:|---|---|
| 1 | Acquisition historique | Une recrue auparavant non Némésis peut acquérir cette reconnaissance historique si une action hostile antérieure au recrutement provoque la mort définitive d'un héros. |
| 2 | Conservation du statut actif | La recrue conserve son statut de héros recruté et ne redevient pas un ennemi. |
| 3 | Antériorité obligatoire | L'action à l'origine de la mort doit avoir été effectuée avant le recrutement, durant une période d'hostilité. |
| 4 | Reconnaissance dans les Archives | Les Archives enregistrent le statut historique de Némésis, l'identité de la victime, la cause de sa mort et les circonstances. |
| 5 | Absence de bonus | Cette reconnaissance n'accorde aucun nouveau bonus statistique Némésis. |
| 6 | Absence de promotion | Elle ne déclenche aucune promotion dans la hiérarchie des ennemis. |
| 7 | Absence de capacité de fuite | Elle ne confère aucune capacité de fuite réservée aux Némésis actifs. Les règles de retraite des héros restent applicables. |
| 8 | Progression inchangée | La recrue continue exclusivement sa progression selon les systèmes applicables aux héros recrutés. |
| 9 | Identité et historique uniques | La reconnaissance complète l'historique de l'entité existante, sans créer de nouvelle entité ni de fiche Némésis indépendante. |
| 10 | Persistance | Cette reconnaissance historique reste conservée après la mort définitive de la recrue, une sauvegarde, un chargement ou un Game Over. |

## ARCH-12.4 — Résolution des responsabilités causales équivalentes

**VALIDÉ EN CONCEPTION — option C : hiérarchie causale déterministe.** Validation explicite du 25 novembre 2026.

Le système doit identifier le véritable responsable d'une mort définitive lorsque plusieurs ennemis y ont contribué, sans attribution arbitraire.

| Nº | Règle | Description |
|---:|---|---|
| 1 | Analyse causale obligatoire | Toute mort définitive impliquant plusieurs responsables potentiels fait l'objet d'une résolution causale. |
| 2 | Cause effective | Le système identifie en priorité les événements et les effets ayant effectivement provoqué la mort. |
| 3 | Responsabilité réelle | La responsabilité est déterminée par la chaîne causale, indépendamment du caractère direct ou indirect de l'attaque. |
| 4 | Intervention déterminante | Une intervention indépendante et décisive peut attribuer la responsabilité principale à son auteur. |
| 5 | Contribution causale | Lorsque plusieurs effets sont conjointement responsables, le système examine leurs contributions respectives à la mort. |
| 6 | Dégâts non prioritaires | La quantité totale de dégâts infligés ne constitue jamais, à elle seule, un critère suffisant de départage. |
| 7 | Chronologie non prioritaire | Le premier ou le dernier attaquant ne bénéficie d'aucune priorité automatique. La chronologie sert uniquement à établir la causalité. |
| 8 | Égalité irréductible | Si aucun responsable principal ne peut être objectivement distingué, tous les responsables identifiés sont enregistrés comme contributeurs. |
| 9 | Absence de récompense artificielle | Une égalité irréductible n'accorde aucun nouveau statut, bonus ou promotion Némésis au titre de cette mort. Les statuts précédemment acquis restent inchangés. |
| 10 | Déterminisme et persistance | La résolution et ses justificatifs sont enregistrés durablement. Une sauvegarde ou un chargement ne doit jamais permettre de recalculer arbitrairement l'attribution. |

### Réconciliation et préséance documentaire

- ARCH-12.3 résout la réserve sur le titre historique d'une recrue auparavant non Némésis dans ARCH-12.1 et la réconciliation ARCH-07/08. Elle ne tranche pas les autres paramètres ouverts d'ARCH-08.
- ARCH-05 : la reconnaissance historique ne donne aucun droit de fuite hostile ; les restrictions des Némésis actifs et des boss établis restent inchangées. La correction historique du 18 novembre autorisant la fuite des ennemis non Némésis est remplacée sur ce point par ARCH-05.
- ARCH-06 : l'acquisition active et les gains hostiles restent réservés aux entités éligibles ; ARCH-12.1 à 12.4 précisent les exceptions historiques et les égalités irréductibles.
- ARCH-12.4 résout la réserve sur les égalités causales dans ARCH-12 : zéro ou un responsable principal, contributeurs multiples possibles ; aucune priorité automatique directe, chronologique ou quantitative.
- ARCH-04/07/09/10/11 : mort définitive, restrictions NG+, possession des équipements, dépouilles et simulation événementielle inchangées.
- V8.3 et Archives : conserver identité, provenance, justification et résolution durable sans duplication ni nouveau tirage au chargement.
- Cas de contrôle à préparer : poison antérieur au recrutement, recrue décédée, deux poisons conjointement mortels, Némésis existants à égalité, intervention indépendante, piège à installateur distinct du déclencheur, environnement sans responsable, sauvegarde/reprise. Aucun test runtime effectué.
- Réserve historique conservée à titre de trace : « La méthode technique de comparaison des contributions causales, le changement de maître d'une invocation et la provenance historique du marquage rouge restent à préciser ou vérifier. » Résolutions de conception : ARCH-12.4 règle le traitement des égalités (contributeurs multiples possibles, zéro ou un responsable principal, sans départage arbitraire) ; ARCH-12.5 fixe l'attribution d'une action au maître qui contrôlait effectivement l'invocation à cet instant. Restent ouverts la méthode technique de comparaison des contributions, les paramètres techniques de prise de contrôle (conditions, durée, coût, résistance et autonomie) et la provenance antérieure indépendante du marquage rouge. Le texte brut des validations conversationnelles n'est pas accessible dans les sources consultées : la conformité mot pour mot aux messages de validation reste donc non certifiée. En revanche, la comparaison des 80 règles versionnées dans les propositions des PR #649–#651 avec les 80 règles de ce document est consignée dans la matrice de traçabilité. Ces réserves ne constituent pas de nouvelles décisions.


### Vérification de provenance — règle 19 ARCH-12

La formulation de la règle 19 retrouvée dans la proposition du 25 novembre 2026 correspond au texte enregistré. La validation explicite des vingt règles couvre le nom rouge et la tête de mort rouge permanents dans les Archives, y compris après le décès du Némésis. La source indépendante antérieure à ARCH-12 reste à retrouver ; les dix-neuf autres formulations initiales restent à certifier mot pour mot. Aucun nouvel arbitrage.


## ARCH-12.5 — Changement de maître des invocations

**VALIDÉ EN CONCEPTION — option C : responsabilité du maître au moment de l'action.** Validation explicite du 25 novembre 2026.

Le principe est de conserver la responsabilité causale de chaque action d'une invocation, indépendamment de ses changements ultérieurs de maître, d'allégeance ou d'autonomie.

### Identification et conservation de la responsabilité

| Nº | Règle | Description |
|---:|---|---|
| 1 | Maître au moment de l'action | Chaque action d'une invocation contrôlée est attribuable au maître qui exerce effectivement son contrôle au moment de cette action. |
| 2 | Identification unique | L'invocation et chacun de ses maîtres disposent d'une identité permettant de retracer leurs responsabilités respectives. |
| 3 | Conservation de l'origine | Chaque action conserve son auteur physique, son responsable causal et son contexte de contrôle. |
| 4 | Effets différés | Les afflictions et autres conséquences persistantes restent attribuables au maître responsable de l'action initiale. |
| 5 | Absence de rétroactivité | Un changement de maître ne transfère jamais automatiquement les responsabilités associées aux actions antérieures. |

### Changements de contrôle

| Nº | Règle | Description |
|---:|---|---|
| 6 | Nouveau maître | Les nouvelles actions contrôlées après un transfert relèvent du nouveau maître. |
| 7 | Changements successifs | Une invocation peut changer plusieurs fois de maître sans perdre l'historique de ses responsabilités. |
| 8 | Contrôle temporaire | Une prise de contrôle temporaire attribue au contrôleur effectif les actions réalisées pendant cette période. |
| 9 | Retour au maître précédent | La récupération du contrôle ne modifie pas les responsabilités acquises durant la période intermédiaire. |
| 10 | Contrôle contesté | Lorsque plusieurs entités exercent simultanément une influence, la responsabilité est établie par l'analyse causale réelle, conformément à ARCH-12.4. Aucun maître n'est désigné arbitrairement. |

### Autonomie et disparition du maître

| Nº | Règle | Description |
|---:|---|---|
| 11 | Invocation autonome | Une invocation devenue indépendante assume la responsabilité de ses nouvelles actions autonomes. |
| 12 | Éligibilité au statut Némésis | Une invocation autonome ne peut acquérir le statut Némésis que si elle satisfait aux conditions générales d'éligibilité. |
| 13 | Mort du maître | Le décès du maître ne supprime pas les responsabilités liées aux actions effectuées sous son contrôle. |
| 14 | Reconnaissance posthume | Si une ancienne action contrôlée provoque ultérieurement la mort définitive d'un héros, le maître décédé peut être reconnu conformément à ARCH-12.2. |
| 15 | Disparition de l'invocation | La disparition, la révocation ou la destruction de l'invocation n'efface pas les conséquences persistantes de ses actions antérieures. |

### Recrutement, attribution et persistance

| Nº | Règle | Description |
|---:|---|---|
| 16 | Recrutement du maître | Son recrutement n'efface pas ses anciennes responsabilités hostiles. ARCH-12.1 et ARCH-12.3 restent applicables. |
| 17 | Changement d'allégeance de l'invocation | Le recrutement ou le changement de faction d'une invocation ne réattribue pas ses anciennes actions. |
| 18 | Réactions en chaîne | Les interventions indépendantes ultérieures sont examinées conformément aux règles générales d'ARCH-12 et d'ARCH-12.4. |
| 19 | Unicité de l'attribution | Une même mort définitive ne peut produire plusieurs attributions principales du statut Némésis. L'invocation et son maître ne reçoivent pas simultanément les bénéfices associés à une même responsabilité. |
| 20 | Persistance et déterminisme | L'historique du contrôle, les responsabilités causales et les résultats d'attribution sont conservés durablement, sans duplication ni modification arbitraire lors d'une sauvegarde, d'un chargement ou d'un Game Over. |

### Réconciliation documentaire et préséance

- ARCH-12.5 précise les règles 08 et 09 d'ARCH-12 : le maître pertinent est le contrôleur effectif au moment de l'action, non celui au moment de la mort. La réserve sur le changement de maître est résolue en conception.
- ARCH-05/06 : aucune nouvelle autorisation de fuite ni modification des conditions générales d'acquisition du statut Némésis.
- ARCH-07/08/09 : restrictions NG+, progression des recrues et règles de possession des équipements inchangées ; aucun transfert automatique d'équipement.
- ARCH-11 : conserver les événements et conséquences persistantes.
- ARCH-12.1/12.2/12.3 : responsabilité historique après recrutement ou décès, sans progression hostile ou posthume interdite.
- ARCH-12.4 : contrôle contesté et contributions multiples résolus sans attribution arbitraire ; zéro ou un responsable principal.
- Archives, afflictions et sauvegardes : conserver les identités, le contexte de contrôle, les responsables d'origine et les résultats durables sans duplication.
- Les conditions de prise de contrôle, sa durée, son coût, les résistances et l'accès à l'autonomie restent à concevoir. Aucun mécanisme de contrôle supplémentaire n'est validé.
- Cas de contrôle à préparer : poison avant transfert, attaque après transfert, contrôle temporaire, retour au maître précédent, décès ou recrutement du maître, autonomie, destruction de l'invocation, égalité causale, sauvegarde pendant transfert.
- La comparaison technique des contributions causales, les preuves historiques encore manquantes et les tests runtime restent ouverts. Aucun changement moteur ni validation technique revendiqués.

## REFONTE-COMP-01 — Bloc 02 : initiative hybride (validation utilisateur du 26 novembre 2026)

Modèle E et INIT-01 à INIT-20 explicitement validés en conception. Les identifiants sont locaux à ce bloc.

- INIT-01 : Un tour correspond au créneau individuel d'un combattant.
- INIT-02 : Un round correspond au cycle des tours de tous les combattants admissibles.
- INIT-03 : Chaque combattant dispose normalement d'un seul tour par round.
- INIT-04 : Le PA inutilisé à la fin du tour est perdu.
- INIT-05 : L'initiative est recalculée au début de chaque round.
- INIT-06 : Elle dépend des caractéristiques et de l'état réel du combattant.
- INIT-07 : Une composante aléatoire limitée apporte de l'incertitude.
- INIT-08 : L'ordre d'initiative est visible par le joueur.
- INIT-09 : L'ordre est verrouillé pendant le round.
- INIT-10 : Les modifications ordinaires d'initiative prennent effet au round suivant.
- INIT-11 : Priorité au combattant possédant la meilleure initiative avant aléatoire.
- INIT-12 : En cas d'égalité persistante, tirage de départage reproductible et mémorisé.
- INIT-13 : Aucun avantage systématique accordé aux héros ou aux ennemis.
- INIT-14 : Un combattant mort avant son tour perd définitivement son action.
- INIT-15 : Une incapacité est évaluée lorsque le combattant atteint son tour.
- INIT-16 : Les nouveaux combattants rejoignent normalement l'ordre d'initiative au round suivant.
- INIT-17 : Un changement de contrôle ne renouvelle ni le tour ni le PA du combattant.
- INIT-18 : Les résultats des tirages d'initiative sont conservés dans la sauvegarde.
- INIT-19 : Une reprise de partie ne déclenche aucun nouveau tirage pour le round en cours.
- INIT-20 : Aucun changement d'état, de rang ou de contrôle ne crée automatiquement un PA supplémentaire.

Préséance : complète V4.2–V4.5 ; un PA unique, attaque préventive imputée au premier tour, bonus collectif léger de guet-apens limité au premier round. Compatible avec ARCH-12.5 : aucun renouvellement par transfert de contrôle. Les coefficients, amplitude numérique, réactions, interruptions et exceptions spécifiques restent ouverts. Aucun ancien catalogue de classes, armes, armures ou compétences réintroduit. Aucun test runtime exécuté.

## REFONTE-COMP-01 — Bloc 03 : formations (validation utilisateur du 26 novembre 2026)

Modèle D : resserrement automatique avec obstacles physiques. FORM-01 à FORM-20 explicitement validées.

- FORM-01 : Cadavres possibles dans les deux camps.
- FORM-02 : Persistance selon la nature physique du corps.
- FORM-03 : Aucune durée universelle de disparition.
- FORM-04 : Un cadavre ne possède ni tour ni PA.
- FORM-05 : Cadavres déplaçables ou destructibles selon leurs propriétés.
- FORM-06 : Encombrement des cadavres adapté à leur morphologie.
- FORM-07 : Obstacles dotés de propriétés physiques propres.
- FORM-08 : Accessibilité dépendante du type d'attaque.
- FORM-09 : Créatures pouvant occuper plusieurs rangs contigus.
- FORM-10 : Une créature multirang conserve une seule identité.
- FORM-11 : Aucun multiplicateur automatique de dégâts lié aux rangs occupés.
- FORM-12 : Aucun PA supplémentaire lié à la taille.
- FORM-13 : Resserrement automatique par segments accessibles.
- FORM-14 : Resserrement gratuit.
- FORM-15 : Ordre relatif des survivants conservé.
- FORM-16 : Aucun dégât automatique causé par le resserrement.
- FORM-17 : Resserrement sans modification de l'ordre d'initiative.
- FORM-18 : Retraits simultanés résolus avant un resserrement unique.
- FORM-19 : Conservation des positions et obstacles dans les sauvegardes.
- FORM-20 : Exploitation éventuelle des cadavres sans annulation de la mort permanente ni duplication d'équipement.

Modèle C pour les grandes créatures recrutées, explicitement validé le 26 novembre 2026 : rangs tactiques et encombrement physique distincts ; quatre combattants conservés, représentation physique et accessibilité anatomique adaptées à leur morphologie. FORM-09 reste applicable ; articulation exacte entre occupation multirang et quatre identités tactiques à arbitrer. Aucun changement de PA, aucune réduction automatique de morphologie. Les modalités de mobilité, chevauchement, collision et recrutement restent ouvertes.

Préséance : remplace les hypothèses provisoires de resserrement inconditionnel du bloc formations ; respecte INIT-09, INIT-14, INIT-20 et les invariants de mort permanente et de non-duplication. Aucun test moteur exécuté.

## REFONTE-COMP-01 — Bloc 04 : mobilité hybride (validation utilisateur du 26 novembre 2026)

Modèle D et MOB-01 à MOB-20 explicitement validés en conception.

- MOB-01 : Déplacement volontaire ordinaire coûtant 1 PA.
- MOB-02 : Déplacement ordinaire limité à un rang adjacent.
- MOB-03 : Permutation possible avec un allié adjacent.
- MOB-04 : Seul l'initiateur dépense son PA.
- MOB-05 : Le déplacement ne modifie pas l'ordre d'initiative du round.
- MOB-06 : Aucun PA supplémentaire accordé par une permutation.
- MOB-07 : Mobilité dépendante de l'anatomie fonctionnelle.
- MOB-08 : Blessures et fractures prises en compte selon leurs conséquences réelles.
- MOB-09 : Prothèses prises en compte dans la capacité locomotrice.
- MOB-10 : Immobilisations évaluées selon leur nature.
- MOB-11 : Impossibilité de traverser un obstacle infranchissable.
- MOB-12 : Prise en compte de l'encombrement physique des combattants.
- MOB-13 : Permutation ordinaire impossible si l'un des participants ne peut physiquement l'effectuer.
- MOB-14 : Déplacement assisté d'un allié possible.
- MOB-15 : Déplacement assisté coûtant normalement 1 PA à l'intervenant.
- MOB-16 : Faisabilité de l'assistance dépendante des capacités physiques et de la masse.
- MOB-17 : Compétences pouvant intégrer attaque et déplacement dans une seule action.
- MOB-18 : Mobilités spéciales définies selon les capacités du combattant.
- MOB-19 : Vérification de la faisabilité avant consommation du PA pour une commande ordinaire.
- MOB-20 : Conservation des positions et conséquences lors de la sauvegarde et de la reprise.

Réconciliation : distinguer déplacement volontaire, assistance, déplacement forcé et resserrement gratuit FORM-13 à FORM-18. MOB-13 concerne la permutation ordinaire, MOB-14 à MOB-16 l'assistance distincte. INIT-09 et INIT-20 restent applicables. Les seuils locomoteurs, modalités multirangs, poussées, attractions et collisions restent à arbitrer. Aucun test moteur exécuté.

## REFONTE-COMP-01 — Bloc 05 : collisions hybrides (validation utilisateur du 26 novembre 2026)

Modèle D et COL-01 à COL-20 explicitement validés en conception.

- COL-01 : Poussées et attractions distinctes des mouvements volontaires.
- COL-02 : Déplacements forcés soumis aux résistances physiques.
- COL-03 : Force de projection opposée aux capacités de résistance.
- COL-04 : Masse et corpulence traitées séparément.
- COL-05 : Stabilité dépendante des appuis et de l'anatomie.
- COL-06 : Ancrages spécifiques pouvant empêcher un déplacement.
- COL-07 : Poussées ordinaires sans dégâts automatiques de collision.
- COL-08 : Projections violentes pouvant provoquer des collisions.
- COL-09 : Cible projetée et cible percutée évaluées séparément.
- COL-10 : Intensité de l'impact influençant les dégâts.
- COL-11 : Protections et résistances physiques prises en compte.
- COL-12 : Blessures localisées possibles selon l'impact.
- COL-13 : Fractures et amputations soumises aux règles anatomiques.
- COL-14 : Déséquilibre ordinaire ne supprimant pas automatiquement le tour.
- COL-15 : Obstacles et cadavres pouvant être percutés.
- COL-16 : Limites de formation ne provoquant pas automatiquement une sortie du combat.
- COL-17 : Déplacements en chaîne limités, sans propagation infinie.
- COL-18 : Aucun PA supplémentaire ni renouvellement de tour.
- COL-19 : Attribution causale conforme aux règles ARCH-12.
- COL-20 : Conservation des conséquences physiques et causales dans les sauvegardes.

Réconciliation : FORM-16 interdit les dégâts automatiques du resserrement, distinct des projections COL-08. MOB-01 à MOB-20 régissent la mobilité volontaire et assistée ; INIT-09 et INIT-20 restent applicables. ARCH-12 et ses compléments régissent la causalité. Les coefficients, catégories et seuils numériques, règles précises de propagation, résolution anatomique et encombrement multirang restent ouverts. Aucun test moteur exécuté.

## REFONTE-COMP-01 — Bloc 06 : ciblage anatomique hybride (validation utilisateur du 26 novembre 2026)

Modèle D et CIB-01 à CIB-20 explicitement validés en conception.

- CIB-01 : Anatomie définie selon la morphologie réelle du combattant.
- CIB-02 : Identifiant stable pour chaque partie anatomique.
- CIB-03 : Une partie absente ne peut pas être directement ciblée.
- CIB-04 : Une prothèse installée peut constituer une cible physique.
- CIB-05 : Accessibilité dépendante des rangs tactiques.
- CIB-06 : Prise en compte de l'encombrement physique.
- CIB-07 : Accessibilité dépendante de la portée de l'attaque.
- CIB-08 : Prise en compte des obstacles et protections physiques.
- CIB-09 : Accessibilité dépendante des propriétés de la compétence.
- CIB-10 : Prise en compte des capacités fonctionnelles de l'attaquant.
- CIB-11 : Distinction entre difficulté et impossibilité de ciblage.
- CIB-12 : Difficulté de ciblage adaptée à la partie anatomique.
- CIB-13 : Affichage des parties accessibles avant engagement de l'action.
- CIB-14 : Explication des principales causes d'inaccessibilité.
- CIB-15 : Inspection anatomique sans consommation de PA.
- CIB-16 : Vérification de l'accessibilité au moment de la résolution.
- CIB-17 : Aucun transfert silencieux vers une autre cible, hors mécanismes explicitement autorisés.
- CIB-18 : Attaques globales et attaques localisées distinctes.
- CIB-19 : Aucun système spécifique de ciblage des organes internes vitaux.
- CIB-20 : Conservation de l'identité anatomique, des états et de la causalité dans les sauvegardes.

Réconciliation : complète les règles existantes de ciblage et HUD, FORM, MOB et COL ; conserve les exceptions d'interception explicitement autorisées et ARCH-12 pour la causalité. Les coefficients, conséquences des blessures et modalités de résolution d'une cible devenue inaccessible restent ouverts. Aucun test moteur exécuté.

## REFONTE-COMP-01 — Bloc 07 : blessures hybrides (validation utilisateur du 26 novembre 2026)

Modèle D et ANA-01 à ANA-20 explicitement validés en conception.

- ANA-01 : Dégradation suivie individuellement pour chaque partie anatomique.
- ANA-02 : Distinction entre dégâts, blessures, fractures et séquelles.
- ANA-03 : Pénalités intermédiaires selon un modèle hybride.
- ANA-04 : Conséquences déterminées par les fonctions anatomiques réelles.
- ANA-05 : Une partie neutralisée n'entraîne pas automatiquement une incapacité générale.
- ANA-06 : Une action nécessitant une fonction perdue devient indisponible.
- ANA-07 : Les fonctions pouvant être compensées restent utilisables selon les capacités restantes.
- ANA-08 : Compatibilité des prothèses avec la morphologie et la partie manquante.
- ANA-09 : Installation d'une prothèse sans effacement de l'historique de l'amputation.
- ANA-10 : Conservation de la dégradation après retrait et réinstallation.
- ANA-11 : Aucune réparation automatique par changement d'équipement.
- ANA-12 : Distinction entre guérison biologique et réparation des prothèses.
- ANA-13 : Affichage des conséquences fonctionnelles dans l'interface.
- ANA-14 : Application aux héros et aux ennemis selon leur morphologie.
- ANA-15 : Aucun effacement automatique des blessures lors d'une promotion ou d'un recrutement.
- ANA-16 : Les prothèses ne doivent pas constituer une stratégie d'optimisation universellement supérieure.
- ANA-17 : Entretien simplifié, sans microgestion des composants individuels.
- ANA-18 : Reconstruction d'une prothèse brisée sans duplication de l'objet.
- ANA-19 : Conservation de la causalité des blessures selon ARCH-12.
- ANA-20 : Conservation des états anatomiques et des progrès de guérison dans les sauvegardes.

Compléments historiques présentés à l'utilisateur et dont la consolidation est explicitement autorisée le 26 novembre 2026 (date historique du 16 novembre rapportée, provenance originale non revérifiée) : progression de guérison conservée ; séquelles permanentes possibles après traitement ; cicatrices et amputations définitives ; aucune repousse à l'infirmerie ; membre endommagé à 80 % inutilisable, à 100 % amputé. Prothèses : fabrication à la forge, découverte en donjon, plusieurs prothèses possibles correspondant à des amputations réelles ; supériorité possible avec contrepartie négative obligatoire ; entretien et détérioration ; réparation immédiate payante chez le forgeron sans attente ; à 80 % inutilisable, à 100 % brisée ; reconstruction possible ; prothèse brisée occupant une place dans l'inventaire. Pas de microgestion ni d'incitation universelle à l'amputation volontaire. Conditions précises de reconstruction et coefficients intermédiaires ouverts.

Réconciliation : CIB, MOB, COL et ARCH-12 applicables ; aucun système spécifique d'organes vitaux, aucun ancien catalogue réintroduit. Aucun test moteur exécuté.

## REFONTE-COMP-01 — Bloc 08 : afflictions hybrides (validation utilisateur du 26 novembre 2026)

Modèle D et AFF-01 à AFF-20 explicitement validés en conception.

- AFF-01 : Distinguer dégâts directs et afflictions.
- AFF-02 : Une affliction possède ses propres conditions d'application.
- AFF-03 : Chaque affliction possède un identifiant stable.
- AFF-04 : Intensité et durée traitées séparément.
- AFF-05 : Mode de cumul spécifique à chaque affliction.
- AFF-06 : Plafonnement adapté aux effets cumulables.
- AFF-07 : Résistances et immunités adaptées à la nature des créatures.
- AFF-08 : Distinction entre résistance aux dégâts et résistance aux afflictions.
- AFF-09 : Afflictions localisées ou globales selon leur nature.
- AFF-10 : Conséquences anatomiques conformes aux règles ANA.
- AFF-11 : Moment de résolution déterminé et reproductible.
- AFF-12 : Aucun contrôle renouvelable indéfiniment sans limite.
- AFF-13 : Aucun changement ordinaire de l'ordre d'initiative pendant le round.
- AFF-14 : Distinction entre purification, neutralisation et guérison.
- AFF-15 : Combinaisons d'afflictions régies par des interactions explicites.
- AFF-16 : Propagations sans boucle infinie.
- AFF-17 : Consultation des effets, intensités et durées dans l'interface.
- AFF-18 : Conservation des contributions de chaque source d'affliction.
- AFF-19 : Attribution des décès indirects conforme à ARCH-12.
- AFF-20 : Conservation des afflictions et de leur progression dans les sauvegardes.

Compléments historiques présentés et consolidation explicitement autorisée le 26 novembre 2026 (provenance originale du 16 novembre non revérifiée) : attaques normales pouvant infliger des dégâts élémentaires et déclencher probabilistiquement une affliction ; attaques dédiées ; résistances et faiblesses globales selon les matériaux équipés ; métal vulnérable à la foudre, bois au feu, conductivité identique pour tous les métaux ; foudre avec impact initial et trois rebonds maximum entre ennemis proches portant du métal, réduction proportionnelle des dégâts aux rebonds. Catalogue de référence : foudre/paralysie, brûlure, poison, gel, saignement, confusion, silence, corrosion, aveuglement, fracture. Effets particuliers, probabilités, durées, coefficients, sélection des cibles et répétition des rebonds restent ouverts. Aucun système général d'usure d'équipement ni ancien catalogue réintroduit. ARCH-12, ANA et INIT applicables. Aucun test moteur exécuté.

## REFONTE-COMP-01 — Bloc 09 : défenses hybrides (validation utilisateur du 26 novembre 2026)

Modèle D et DEF-01 à DEF-20 explicitement validés en conception.

- DEF-01 : Distinction entre garde, parade, esquive et interception.
- DEF-02 : Distinction entre défenses passives et techniques actives.
- DEF-03 : Préparation défensive ordinaire consommant 1 PA.
- DEF-04 : Déclenchement d'une défense préparée sans second PA.
- DEF-05 : Aucun stockage du PA inutilisé.
- DEF-06 : Durée et nombre de déclenchements explicitement limités.
- DEF-07 : Garde pouvant réduire les dégâts reçus.
- DEF-08 : Parade réservée aux attaques compatibles.
- DEF-09 : Esquive dépendante des capacités fonctionnelles.
- DEF-10 : Esquive sans changement automatique de rang.
- DEF-11 : Interception nécessitant une capacité appropriée.
- DEF-12 : Interception physique dépendante des rangs, obstacles et capacités locomotrices.
- DEF-13 : Protection à distance possible selon les propriétés de la compétence.
- DEF-14 : Conservation des règles antérieures d'interception anatomique.
- DEF-15 : Vérification des capacités défensives lors du déclenchement.
- DEF-16 : Possibilité de dégâts résiduels et de blessures malgré une défense.
- DEF-17 : Aucun déclenchement automatique d'une contre-attaque supplémentaire.
- DEF-18 : Résolution déterministe des défenses concurrentes, sans chaîne infinie.
- DEF-19 : Respect des règles de causalité ARCH-12.
- DEF-20 : Conservation des préparations et déclenchements dans les sauvegardes.

Réconciliation : INIT, MOB, CIB, ANA et ARCH-12 applicables. La préparation dépense le PA, sans stockage du PA inutilisé ; les règles existantes d'interception anatomique sont conservées. Durées, probabilités, priorités concurrentes et coefficients ouverts. Aucun ancien catalogue réintroduit. Aucun test moteur exécuté.

## REFONTE-COMP-01 — Bloc 10 : combos progressifs (validation utilisateur du 26 novembre 2026)

Modèle D et COM-01 à COM-20 explicitement validés en conception.

- COM-01 : Distinction entre combos individuels, synergies successives et attaques synchronisées.
- COM-02 : Combinaisons soumises à des conditions de compatibilité explicites.
- COM-03 : Découverte des combos inconnus par expérimentation réussie.
- COM-04 : Conservation collective et permanente des combos découverts.
- COM-05 : Connaissance distincte de la capacité à exécuter un combo.
- COM-06 : Attaques synchronisées impliquant deux à quatre combattants.
- COM-07 : Chaque participant engage son propre PA pendant son tour.
- COM-08 : Aucun changement de l'ordre d'initiative.
- COM-09 : Engagements synchronisés réalisés dans le même round.
- COM-10 : Résolution lorsque toutes les conditions nécessaires sont réunies.
- COM-11 : Vulnérabilité des combattants pendant leur préparation.
- COM-12 : Protection possible conformément aux règles DEF.
- COM-13 : Interruption dépendante des effets subis et des capacités nécessaires.
- COM-14 : PA déjà engagé perdu en cas d'interruption.
- COM-15 : PA non encore engagé restant disponible pendant le tour correspondant.
- COM-16 : Combo réduit possible uniquement si une variante compatible existe.
- COM-17 : Nouvelle vérification des positions, cibles et capacités avant résolution.
- COM-18 : Puissance et effets adaptés aux contributions réelles, sans duplication d'actions.
- COM-19 : Attribution des conséquences conforme aux règles ARCH-12.
- COM-20 : Conservation des préparations, interruptions et découvertes dans les sauvegardes.

Réconciliation : INIT, DEF, AFF, CIB et ARCH-12 applicables. Conditions précises d'interruption, variantes réduites et coefficients ouverts. Aucun ancien catalogue réintroduit. Aucun test moteur exécuté.

## REFONTE-COMP-01 — Bloc 11 : invocations hybrides (validation utilisateur du 26 novembre 2026)

Modèles D de fonctionnement et D d'occupation de la formation, INV-01 à INV-20 explicitement validés en conception. Quatre combattants principaux conservés ; occupation adaptée à la nature physique et tactique ; possession sans téléportation automatique.

- INV-01 : Distinction entre invocation commandée, semi-autonome, indépendante et possession.
- INV-02 : Identité unique de chaque entité individualisée.
- INV-03 : Création d'une invocation par une action coûtant normalement 1 PA.
- INV-04 : Conditions d'invocation adaptées à la capacité utilisée.
- INV-05 : Occupation physique adaptée à la morphologie.
- INV-06 : Aucun remplacement automatique d'un combattant principal.
- INV-07 : Nombre d'invocations simultanées explicitement limité.
- INV-08 : Modes de commande et coûts définis selon la nature de l'invocation.
- INV-09 : Initiative propre pour les invocations disposant d'un tour indépendant.
- INV-10 : Nouveaux combattants intégrés normalement au round suivant.
- INV-11 : Possession soumise à des conditions d'éligibilité.
- INV-12 : Résistance au contrôle adaptée à la nature et à l'état de la cible.
- INV-13 : Durée du contrôle explicitement définie.
- INV-14 : Aucun renouvellement du PA ou du tour lors d'un transfert.
- INV-15 : Aucun effacement des blessures et afflictions par changement de maître.
- INV-16 : Conséquences du décès du maître adaptées à la nature de l'invocation.
- INV-17 : Aucune chaîne illimitée d'invocations ou de possessions.
- INV-18 : Distinction entre disparition, révocation, libération et mort réelle.
- INV-19 : Respect intégral des règles de responsabilité ARCH-12.5.
- INV-20 : Conservation des liens de contrôle, états et actions dans les sauvegardes.

Réconciliation : INIT, FORM, ANA, AFF et ARCH-12.5 applicables. Coûts précis de commande, limites numériques, résistance, libération et modalités d'occupation ouverts. Aucun ancien catalogue réintroduit. Aucun test moteur exécuté.

## REFONTE-COMP-01 — Bloc 12.1 — Arbitrages de mortalité (26 novembre 2026)

**VALIDÉ EN CONCEPTION :** passage à zéro PV modèle D (résolution contextuelle) ; résolution D4 (résistance dynamique et exceptions explicites) ; hasard A (aucun tirage supplémentaire après résolution des dégâts) ; évolution critique C (aggravation dynamique selon état et effets subis) ; application héros/ennemis C (principes communs adaptés à la nature de chaque créature).

Réconciliation : mort permanente irréversible ; INIT (aucun renouvellement de PA ni réordonnancement ordinaire), ANA (fonctions anatomiques), AFF (effets persistants), ARCH-12 (causalité), non-létalité directe des pièges d'exploration conservés. Aucun système spécifique d'organes vitaux réintroduit. Les règles MORT, la formule de résistance, les seuils, les modalités de stabilisation et les transitions détaillées restent à valider. Aucun test moteur exécuté.

## REFONTE-COMP-01 — Bloc 12.1 : règles MORT V2 (validation utilisateur du 26 novembre 2026)

MORT-01 à MORT-20 explicitement validées en conception, en complément des cinq arbitrages de mortalité précédents.

- MORT-01 : Séparation des états biologique, fonctionnel, de conscience et de stabilité physique.
- MORT-02 : Distinction entre incapacité, neutralisation et état critique.
- MORT-03 : Incapacité locale sans neutralisation générale automatique.
- MORT-04 : Conservation des actions compatibles avec les fonctions réellement disponibles.
- MORT-05 : Neutralisation non létale possible, sans perte systématique de tous les PV.
- MORT-06 : Passage à 0 PV résolu contextuellement selon le modèle D.
- MORT-07 : Mort immédiate déterminée par une résistance dynamique et des exceptions explicitement définies.
- MORT-08 : Aucun tirage supplémentaire de survie après résolution des dégâts.
- MORT-09 : Aggravation critique dynamique selon l'état physique et les effets subis.
- MORT-10 : Aucune phase d'agonie obligatoire ni durée minimale de survie garantie.
- MORT-11 : Stabilisation distincte des soins, de la purification et du rétablissement fonctionnel.
- MORT-12 : Aucun effacement automatique des blessures, amputations ou afflictions lors d'un sauvetage.
- MORT-13 : Aucun renouvellement du PA ni changement ordinaire d'initiative après rétablissement.
- MORT-14 : Aucune réinitialisation automatique de la résistance critique par des soins ordinaires ou une stabilisation.
- MORT-15 : Aucun décès automatique résultant de la seule incapacité à combattre.
- MORT-16 : Mort définitive irréversible après confirmation.
- MORT-17 : Principes communs aux héros et ennemis, adaptés à la nature des créatures.
- MORT-18 : État physique, dangers critiques et possibilités d'intervention communiqués au joueur selon les informations accessibles.
- MORT-19 : Attribution causale conforme à ARCH-12, y compris pour les décès différés.
- MORT-20 : Conservation déterministe des états, transitions et conséquences dans les sauvegardes.

Réconciliation : INIT, FORM, MOB, ANA, AFF, INV, ARCH-12 et non-létalité directe des pièges d'exploration préservés. Seuils, coefficients et modalités précises d'intervention ouverts. Aucun système spécifique d'organes vitaux réintroduit. Aucun test moteur exécuté.

## REFONTE-COMP-01 — Bloc 12.2 — Exclusion du transport (26 novembre 2026)

**VALIDÉ EN CONCEPTION — décision directe :** « pas de transport pendant et après le combat. Après un combat si un héros ne peut se déplacer ou on l’abandonne sur place ou on rentre au hub, ce qui termine la quête, mission ».

Aucun système de portage, traînage, transport collectif ou transfert entre porteurs de héros pendant ou après le combat. Les propositions SAUV relatives au transport sont abandonnées. Préséance sur les clauses antérieures autorisant le transport des héros, notamment ARCH-04 règle 2 pour sa composante transport. MOB-14 à MOB-16 : articulation du déplacement assisté avec cette interdiction à clarifier ; ne pas assimiler automatiquement déplacement forcé et transport. Le devenir du héros abandonné reste soumis à ARCH-04. Le retour au hub dans cette situation termine la quête ou mission en cours ; distinction entre fin de tentative et clôture définitive, modalités de retour du héros immobilisé, récupération des dépouilles et transport des captifs à clarifier explicitement. Aucun test moteur exécuté.

## REFONTE-COMP-01 — Bloc 12.2 — Retour au hub et clôture définitive (26 novembre 2026)

**VALIDÉ EN CONCEPTION — accord direct :** « Pour LITD 1, je valide le retour au hub : héros immobilisé option A, devenir de la mission option B. Réconcilie les décisions antérieures en conséquence. »

Après combat, si un héros vivant ne peut se déplacer, le joueur choisit entre l'abandon sur place et le retour au hub. Dans ce dernier cas, le héros immobilisé revient avec la compagnie et peut y être soigné ; la quête ou mission en cours est définitivement terminée et non reprenable. Aucun transport manuel pendant ou après le combat.

Préséance ciblée : V4.9/V5.0 (reprise des missions abandonnées) ne permettent pas de reprendre une mission clôturée par ce retour au hub ; les autres situations de retraite ou abandon ne sont pas redéfinies par cet accord. ARCH-04 : devenir contextuel du héros laissé sur place conservé ; composante transport manuel écartée. Les restrictions de retour liées aux autres situations (captivité, séparation, danger actif) ne sont pas levées implicitement. MORT, ANA, AFF, ARCH-12 et V8.3 : aucune résurrection, guérison automatique, annulation des conséquences ni duplication. Le retour ne garantit pas la survie d'un héros critique. MOB-14 à MOB-16 : déplacement assisté à distinguer du transport interdit ; arbitrage restant. Récupération des dépouilles, extraction des captifs, modalités temporelles du retour et qualification du résultat de mission restent à préciser. Aucun test moteur exécuté.

## REFONTE-COMP-01 — Bloc 12.2 — Consolidation finale (26 novembre 2026)

**VALIDÉ EN CONCEPTION — accord direct :** « Pour LITD 1, je valide le déplacement assisté option B et le devenir des dépouilles option B. Réconcilie les règles et termine le bloc 12.2. »

Synthèse normative des accords du bloc 12.2 :
- Aucun déplacement assisté volontaire d'un héros ; chaque héros se déplace par ses propres moyens selon ses capacités. MOB-14, MOB-15 et MOB-16 sont abrogées pour le déplacement assisté des héros. MOB-13 et les autres règles compatibles restent applicables.
- Aucun transport manuel de héros pendant ou après le combat, y compris portage, traînage et transport collectif. ARCH-04 règle 2 est remplacée pour sa composante transport ; libération et secours compatibles restent possibles.
- Après combat, un héros vivant incapable de se déplacer est abandonné sur place ou revient au hub avec la compagnie ; ce retour clôt définitivement la mission concernée, sans reprise. ARCH-04 régit le devenir du vivant abandonné. V4.9/V5.0 et les règles de reprise ne s'appliquent pas à cette clôture spécifique.
- Les dépouilles des héros morts restent sur place ; aucune récupération de dépouille au hub. Seuls leurs équipements accessibles peuvent être récupérés selon possession réelle, sans duplication. FORM-05 et FORM-20 ne permettent pas de contourner cette interdiction ; les interactions physiques tactiques compatibles avec FORM et COL restent applicables.
- Poussées, attractions et déplacements forcés de combat restent distincts du transport et de l'assistance volontaire. MORT, ANA, AFF, INIT, ARCH-12 et V8.3 restent applicables ; aucun soin automatique, résurrection ou effacement des conséquences.
- Les propositions SAUV antérieures non validées sont abandonnées. Les modalités temporelles du retour, la qualification du résultat de mission et les cas de captifs relèvent des blocs suivants ; aucune extension implicite aux autres retraites ou à l'extraction des captifs.

Bloc 12.2 clos pour les arbitrages de conception. Contrôles transversaux, implémentation et tests runtime non réalisés. Vérifications futures : interdiction d'assistance et de transport ; retour du vivant immobilisé et clôture non reprenable ; abandon sans décès automatique ; dépouille non extraite et équipement unique ; persistance et reprise transactionnelle.

## REFONTE-COMP-01 — Bloc 12.3 — Navigation après retraite (26 novembre 2026)

**VALIDÉ EN CONCEPTION — accord direct :** « Pour LITD 1, je valide les arbitrages de navigation après retraite suivants : franchissement C, position A, persistance des ennemis C, blocage stratégique A. Réconcilie ces décisions avec les règles de combat et révise les règles RET. »

RET-NAV-01 : Le franchissement après retraite dépend des obstacles et conditions réelles ; la fuite ne valide pas automatiquement la rencontre.
RET-NAV-02 : Retour au nœud d'origine si accessible ; si inaccessible, issue à arbitrer, sans téléportation implicite.
RET-NAV-03 : Persistance des ennemis et évolution contextuelle selon les règles applicables ; aucune réinitialisation ni résurrection automatique.
RET-NAV-04 : Blocage stratégique légitime accepté sans création artificielle de passage ; distinct d'un défaut de génération.

Réconciliation : V8.3 n°1, V7.38, V7.43, ARCH-01/02/03 et V7.49 restent applicables. Les itinéraires alternatifs et secrets ne sont utilisables que si réellement accessibles. La stabilité de la carte et les conséquences confirmées sont préservées ; aucun nouveau tirage par fuite. La retraite tactique reste distincte du retour au hub ; le bloc 12.2 interdit transport et assistance des héros et clôt définitivement la mission lors du retour au hub avec héros immobilisé après combat. ARCH-04 régit les abandons, ARCH-05 la fuite ennemie, ARCH-12 la causalité, INIT les PA et l'ordre des tours. Les quatre arbitrages tactiques antérieurement proposés (modèle, rangs, boss, objets), coûts, interruptions, séparation des héros et destination si origine inaccessible restent ouverts. Les propositions RET-01 à RET-30 ne sont pas globalement approuvées par cet accord ; RET-21 à RET-30 doivent être relues à la lumière des quatre règles NAV ci-dessus. Contrôles de graphe à rattacher au validateur existant, non exécutés. Aucun changement moteur.

## REFONTE-COMP-01 — Bloc 12.3 — Retraite exclusivement collective (26 novembre 2026)

**VALIDÉ EN CONCEPTION — accord direct :** « La retraite est pour toute la compagnie ».

RET-COLLECTIF-01 : La commande de retraite concerne exclusivement la compagnie entière. Aucune commande de retraite volontaire individuelle. La proposition RET-02 autorisant la retraite individuelle est écartée. La résolution des cas d'immobilisation et d'abandon reste régie par ARCH-04 et le bloc 12.2, sans transport ni décès automatique. Ne pas assimiler ordre collectif à garantie de sortie de chaque héros ; modalités de résolution, coût en PA, délai, interruption et objets de fuite restent à arbitrer. RET-NAV-01 à 04 conservées. Aucune validation implicite des autres propositions RET. Aucun test moteur.

## REFONTE-COMP-01 — Bloc 12.3 — Arbitrages tactiques collectifs (26 novembre 2026)

**VALIDÉ EN CONCEPTION — accord direct :** « Pour LITD 1, je valide les arbitrages de retraite collective suivants : coût B, conditions de réussite C, interruption C, objets de fuite C, restrictions C. Réconcilie les règles RET et prépare leur validation définitive. »

RET-TACT-01 : Une tentative collective consomme 1 PA du héros actif ; aucune tentative individuelle successive.
RET-TACT-02 : Conditions physiques obligatoires puis résolution contextuelle du risque ; aucun coefficient ni probabilité fixe validés.
RET-TACT-03 : Interruption uniquement par capacités et réactions admissibles, sans attaque gratuite systématique ni renouvellement de PA.
RET-TACT-04 : Objets de fuite comme action indépendante ou intégrée selon leurs propriétés explicites ; aucun contournement implicite des contraintes physiques.
RET-TACT-05 : Restrictions contextuelles selon positions, obstacles, sorties et capacités ennemies ; aucune interdiction universelle fondée uniquement sur la catégorie boss.

Réconciliation : RET-COLLECTIF-01 et RET-NAV-01 à 04 conservées. INIT et DEF encadrent PA, initiative et réactions ; MOB, FORM, COL, ANA, AFF et MORT encadrent faisabilité physique et conséquences ; ARCH-04 régit les abandons, ARCH-05 la fuite ennemie, ARCH-12 la causalité, V8.3 la persistance. Bloc 12.2 conservé, notamment interdiction de transport et d'assistance volontaire et clôture définitive lors du retour au hub avec héros immobilisé après combat. Aucun nouveau tirage de carte ni passage artificiel.

Les trente propositions RET restent à valider globalement. À préciser avant clôture : héros nouvellement immobilisé pendant la tentative (consentement à l'abandon), destination si origine inaccessible, délai et état tactique lors d'un nouvel affrontement, conditions d'engagement et d'échec. Ne pas déduire une validation de ces modalités du présent accord. Aucun test moteur ni fusion.

## REFONTE-COMP-01 — Bloc 12.3 — Derniers cas limites (26 novembre 2026)

**VALIDÉ EN CONCEPTION — accord direct :** « go, et je valide les réponses C pour les derniers cas limite à résoudre » (trois options C de la proposition précédente).

RET-LIM-01 : Si un héros devient immobilisé pendant une tentative collective, demander une nouvelle confirmation : abandonner ou interrompre la retraite. Aucun retour arrière des dégâts ni restitution du PA engagé.
RET-LIM-02 : Si le nœud d'origine est inaccessible, retraite possible uniquement par une autre sortie réelle et accessible ; aucun retour automatique au hub ni passage artificiel.
RET-LIM-03 : Nouvel affrontement selon les conditions réelles, avec conservation des états pertinents ; prévenir les exploitations de PA, initiative, surprise et effets temporaires. Aucun délai chiffré ni algorithme de transition validé.

Réconciliation : RET-COLLECTIF-01, RET-NAV-01 à 04 et RET-TACT-01 à 05 conservées. RET-14 doit inclure la confirmation des abandons nouveaux ; RET-22 inclut l'exception de sortie réelle alternative ; RET-27/28 incluent la continuité des états pertinents lors du nouvel affrontement. ARCH-04, INIT, DEF, V8.3 et bloc 12.2 restent applicables. Validation globale des trente règles RET encore attendue ; aucune implémentation ni fusion.

## REFONTE-COMP-01 — Bloc 12.3 — Registre définitif RET (26 novembre 2026)

**VALIDÉ EN CONCEPTION — accord direct :** « Je valide définitivement les trente règles RET-01 à RET-30 dans leur dernière version consolidée. Enregistre-les, vérifie les contrôles automatisés, clôture la conception du bloc 12.3 et commence le bloc 12.4 consacré à la capture et à la contention. »

- RET-01 : La retraite est distincte du retour au hub.
- RET-02 : La retraite concerne exclusivement toute la compagnie.
- RET-03 : La résolution est collective et tient compte de l'état de chaque héros.
- RET-04 : Les capacités anatomiques réelles conditionnent la fuite.
- RET-05 : Aucun transport ni déplacement assisté.
- RET-06 : Une tentative coûte 1 PA au héros actif.
- RET-07 : Aucun remboursement du PA après une tentative engagée qui échoue ou est interrompue.
- RET-08 : Aucun renouvellement des PA ni modification artificielle de l'initiative en cas d'échec.
- RET-09 : Seules les capacités et réactions admissibles peuvent interrompre la retraite.
- RET-10 : Aucune chaîne illimitée d'interceptions.
- RET-11 : Les objets de fuite constituent une action indépendante ou intégrée selon leurs propriétés.
- RET-12 : Aucun objet de fuite universellement efficace.
- RET-13 : Un héros entravé peut être libéré par des moyens compatibles avant la retraite.
- RET-14 : Confirmation explicite des abandons prévisibles et nouvellement nécessaires pendant la tentative. Le refus interrompt la retraite sans annuler les conséquences déjà subies.
- RET-15 : Aucun décès automatique par abandon.
- RET-16 : Restrictions contextuelles, justifiées et communiquées au joueur.
- RET-17 : Conservation des conséquences physiques et matérielles.
- RET-18 : Retraite distincte de la fuite des Némésis.
- RET-19 : Aucune poursuite continue après la sortie du combat.
- RET-20 : Persistance déterministe des tentatives et résultats confirmés.
- RET-21 : Aucune validation automatique de la rencontre.
- RET-22 : Retour au nœud d'origine accessible ou, à défaut, utilisation d'une autre sortie réelle et accessible.
- RET-23 : Franchissement conditionné par les obstacles réels.
- RET-24 : Utilisation des itinéraires alternatifs accessibles.
- RET-25 : Utilisation des passages secrets accessibles.
- RET-26 : Aucune création artificielle de passage.
- RET-27 : Persistance et évolution contextuelle des ennemis, y compris lors d'un nouvel affrontement.
- RET-28 : Aucune réinitialisation artificielle de la carte, de la rencontre ou des états tactiques pertinents.
- RET-29 : Blocages stratégiques légitimes autorisés.
- RET-30 : Détection des blocages accidentels à intégrer au validateur existant.

Bloc 12.3 clos en conception. Paramètres, implémentation, tests runtime et contrôle transversal restent ouverts. Les décisions RET-NAV, RET-COLLECTIF, RET-TACT et RET-LIM sont consolidées par ce registre ; aucune extension aux règles de capture ou extraction de captifs. Bloc 12.4 ouvert en lecture seule.


## REFONTE-COMP-01 — Bloc 12.4 — Registre de suivi documentaire (27 novembre 2026)

Chantier ouvert : réconciliation des validations historiques de capture, contention, extraction et recrutement. Aucun nouvel arbitrage de gameplay validé par cette ouverture.

- Socle : PR #664 fusionnée, commit 89c1926e979447203f2b4ac5d8a8489e6f30410f ; identité du document fusionné vérifiée et 250 identifiants INIT à RET retrouvés. Les abrogations explicites restent applicables.
- À réconcilier : V7.46–V7.69 pertinentes, ARCH-05/07/09/12, bloc 12.2 et RET. Vérifier les textes originaux, leur préséance et leur présence effective dans main ou une PR.
- À auditer : décisions explicites de la conversation, notamment abandon des anciens catalogues de classes, compétences, armes et armures. Ne restaurer aucun ancien développement.
- Traçabilité : texte de validation, date, identifiant, fichier, commit, PR, contrôles et éventuel remplacement. Les preuves manquantes restent signalées ; aucune exhaustivité revendiquée.
- Benchmark et arbitrages restants à terminer avant validation. Aucun changement moteur, aucun test runtime, aucune fusion de ce bloc autorisée à ce stade.


### Registre historique de capture — 27 novembre 2026

Onze sources historiques transcrites dans [REFONTE_COMP_CAPTURE_PREUVES.md](REFONTE_COMP_CAPTURE_PREUVES.md), avec clauses de préséance et limites de réactivation. Registre de preuve, non nouveau catalogue normatif. V7.64 reste incomplet.

Décisions d'abandon rapportées dans le suivi de conversation : anciens catalogues de classes/spécialisations, arbres et compétences/ultimes, armes et armures à reconstruire de zéro ; ne pas réintroduire les anciens systèmes. Identités narratives et références artistiques conservées. Formulations originales et dates à rapprocher des échanges avant certification exhaustive. CIB-19 interdit déjà le système spécifique d'organes internes vitaux. Aucun effacement de fichiers historiques ni changement moteur.


### Bloc 12.4 — Synthèse de réconciliation documentaire (27 novembre 2026)

Synthèse de règles déjà approuvées, non nouvel arbitrage : V7.46 éligibilité contextuelle (ARCH-07 prévaut : mini-boss, Némésis et boss NG+ exclusivement) ; V7.47 sept familles combinables ; V7.48 moteur probabiliste contextuel à cinq facteurs et probabilité réelle avant engagement ; V7.51 résistance temporaire contextuelle plafonnée ; V7.52 apprentissage collectif ; V7.54 recherches PNJ ; V7.58 sécurisation, contention, transport et extraction distincts, capacité limitée hors inventaire, aucun transfert automatique ; ARCH-09 désarmement physique conditionnel ; V7.60/69 recrutement garanti du captif éligible extrait et conservé, délai fini en expéditions admissibles ; V8.3 persistance sans duplication ni nouveau tirage. Preuves détaillées : REFONTE_COMP_CAPTURE_PREUVES.md.

Préséance : refus définitif historique remplacé par V7.60 ; ancienne restriction NG+ remplacée par ARCH-07 ; clauses anciennes de classes, maîtrise et emplacements suspendues ; CIB-19 exclut simulation spécifique des organes vitaux. Bloc 12.2 ne supprime pas le transport des captifs ennemis. V7.64 texte original introuvable après recherche GitHub et historique conversationnel ; préserver seulement dispositions corroborées (évasion distincte de fuite volontaire Némésis, éligibilité avant probabilité).

Benchmark partiel, sources secondaires Wartales : https://game.wiki/wartales/prisoners ; https://game.wiki/wartales/chains ; https://progameguides.com/wartales/how-to-capture-prisoners-animals-in-wartales/ ; comparaison indicative : équipement, action, accessibilité, confiance et surveillance. Ne pas importer seuil universel ni microgestion. Source éditeur FFT : https://na.finalfantasy.com/en/news/1002770/ (positionnement/recrutement/perte permanente, pas de formule de capture). Benchmark complet non acquis. Arbitrages encore ouverts : coût PA, moment de retrait tactique, sécurisation intégrée ou distincte, résolution des ruptures, capacité et incidents de transport. Aucun choix nouveau validé, aucun test runtime.


### Bloc 12.4 — CAP-A : coût hybride (27 novembre 2026)

**VALIDÉ EN CONCEPTION : option D et CAP-A01 à CAP-A12.** Accord explicite : « Je valide l'option D et les douze règles CAP-A01 à CAP-A12. Enregistre-les dans la PR #665, vérifie les contrôles et passe à CAP-B. »

- CAP-A01 : Une tentative ordinaire coûte 1 PA.
- CAP-A02 : L'inspection et la consultation des probabilités sont gratuites.
- CAP-A03 : Une tentative impossible ne consomme aucun PA.
- CAP-A04 : Une tentative engagée qui échoue ne rembourse pas le PA.
- CAP-A05 : Certaines méthodes nécessitent une préparation préalable.
- CAP-A06 : Une neutralisation préalable ne constitue pas automatiquement une capture.
- CAP-A07 : Plusieurs combattants peuvent contribuer à une capture.
- CAP-A08 : Chaque participant dépense ses propres PA pour ses actions actives.
- CAP-A09 : Une future compétence peut combiner attaque et capture si ses propriétés le permettent.
- CAP-A10 : Aucun renouvellement de PA ni modification artificielle de l'initiative.
- CAP-A11 : Les effets des tentatives précédentes sont conservés conformément à V7.51.
- CAP-A12 : Le résultat confirmé est sauvegardé sans nouveau tirage au rechargement.

Préséance : INIT, COM, MORT, V7.46–48, V7.51 et V8.3 conservés. CAP-A03 concerne l'impossibilité constatée avant engagement ; CAP-A04 concerne l'échec après engagement. Aucun catalogue ancien réintroduit. CAP-B à E ouverts. Aucun test runtime.


### Bloc 12.4 — CAP-B : retrait tactique immédiat (27 novembre 2026)

**VALIDÉ EN CONCEPTION : option C et CAP-B01 à CAP-B12.** Accord explicite : « Je valide l'option C et les douze règles CAP-B01 à CAP-B12. Enregistre-les dans la PR #665, vérifie les contrôles et passe à CAP-C. »

- CAP-B01 : Une capture réussie retire immédiatement la cible des combattants hostiles actifs.
- CAP-B02 : Le captif reste physiquement présent sur le champ de bataille.
- CAP-B03 : Son encombrement dépend de sa morphologie et de son état.
- CAP-B04 : La capture ne constitue pas un recrutement immédiat.
- CAP-B05 : Le captif ne dispose plus d'actions offensives ordinaires tant que la capture reste effective.
- CAP-B06 : Les blessures, afflictions et états critiques persistent.
- CAP-B07 : Le captif reste exposé aux effets physiques et environnementaux applicables.
- CAP-B08 : Aucun désarmement automatique.
- CAP-B09 : Aucun soin automatique lors de la capture.
- CAP-B10 : Une rupture de contention peut restaurer le statut hostile selon les capacités réelles.
- CAP-B11 : Aucun renouvellement artificiel du PA ou du tour lors d'une rupture.
- CAP-B12 : Identité, position, état de capture et conséquences conservés dans la sauvegarde.

MORT et ARCH-12 régissent la mort éventuelle du captif ; fin du combat à réconcilier au bloc 12.5. CAP-C à E ouverts. Aucun test runtime.


### Bloc 12.4 — CAP-C : sécurisation hybride (27 novembre 2026)

**VALIDÉ EN CONCEPTION : option C et CAP-C01 à CAP-C12.** Accord explicite : « Je valide l'option C et les douze règles CAP-C01 à CAP-C12. Enregistre-les dans la PR #665, vérifie les contrôles et passe à CAP-D. »

- CAP-C01 : Distinguer capture effective et niveau de sécurisation.
- CAP-C02 : Une méthode compatible peut assurer simultanément capture et sécurisation.
- CAP-C03 : Une sécurisation intégrée ne consomme aucun PA supplémentaire.
- CAP-C04 : Une sécurisation active distincte coûte normalement 1 PA.
- CAP-C05 : La contention doit être compatible avec la nature et l'anatomie du captif.
- CAP-C06 : Un autre combattant peut effectuer la sécurisation.
- CAP-C07 : Un captif insuffisamment sécurisé présente des risques contextuels de rupture.
- CAP-C08 : Une contention peut être renforcée, dégradée ou rompue selon ses propriétés.
- CAP-C09 : Le renforcement ne garantit pas une sécurité absolue dans toutes les situations.
- CAP-C10 : Le joueur peut consulter gratuitement l'état de sécurisation et les risques connus.
- CAP-C11 : Aucun désarmement, soin ou transport automatique lors de la sécurisation.
- CAP-C12 : L'état de contention, les ressources engagées et leurs conséquences sont sauvegardés.

CAP-D et CAP-E restent ouverts. Aucun seuil numérique ni catalogue de compétences validé. Aucun test runtime.


### Bloc 12.4 — CAP-D : rupture hybride et contextuelle (27 novembre 2026)

**VALIDÉ EN CONCEPTION : option D et CAP-D01 à CAP-D16.** Accord explicite : « Je valide l'option D et les seize règles CAP-D01 à CAP-D16. Enregistre-les dans la PR #665, vérifie les contrôles et passe à CAP-E. »

- CAP-D01 : La rupture de contention dépend des circonstances réelles.
- CAP-D02 : Un captif suffisamment capable peut tenter activement de se libérer.
- CAP-D03 : Une tentative active ordinaire utilise son unique PA au créneau prévu par l'initiative.
- CAP-D04 : Une intervention extérieure compatible peut libérer un captif.
- CAP-D05 : La dégradation ou l'expiration d'une contention peut provoquer sa rupture.
- CAP-D06 : Chaque contention possède des propriétés adaptées à sa nature.
- CAP-D07 : Les capacités anatomiques, physiques ou surnaturelles influencent les possibilités de rupture.
- CAP-D08 : Une rupture peut être certaine, impossible ou probabiliste selon les conditions.
- CAP-D09 : Aucun tirage universel obligatoire à chaque round.
- CAP-D10 : Une rupture partielle peut laisser subsister des entraves fonctionnelles.
- CAP-D11 : Une libération complète ne garantit pas la capacité de reprendre le combat.
- CAP-D12 : Aucun PA supplémentaire ni tour artificiellement renouvelé.
- CAP-D13 : Une nouvelle capture de la même créature reste possible sous réserve d'éligibilité.
- CAP-D14 : Les blessures, équipements, afflictions et historiques pertinents persistent après libération.
- CAP-D15 : La rupture ne permet pas de contourner les restrictions de fuite volontaire ARCH-05.
- CAP-D16 : Les tentatives, ruptures et conséquences sont enregistrées sans nouveau tirage au rechargement.

CAP-D03 conserve le créneau d'initiative du captif pour une tentative de libération, sans actions offensives ordinaires tant que la capture reste effective. Coefficients, fréquences et durées ouverts. CAP-E reste ouvert. Aucun test runtime.


### Bloc 12.4 — CAP-E : transport contextualisé (27 novembre 2026)

**VALIDÉ EN CONCEPTION : option D et CAP-E01 à CAP-E20.** Accord explicite : « Je valide l'option D et les vingt règles CAP-E01 à CAP-E20. Enregistre-les dans la PR #665, vérifie les contrôles et lance l'audit transversal complet du bloc 12.4. »

- CAP-E01 : Le transport des captifs utilise une capacité distincte de l'inventaire.
- CAP-E02 : Chaque captif mobilise une capacité adaptée à sa nature et sa morphologie.
- CAP-E03 : Les moyens de transport doivent être compatibles avec le captif.
- CAP-E04 : La capacité disponible est consultable avant engagement d'une capture lorsque les informations nécessaires sont connues.
- CAP-E05 : Une capacité insuffisante ne rend pas automatiquement la capture impossible, mais peut empêcher le transport.
- CAP-E06 : Aucun dépassement artificiel de la capacité de transport.
- CAP-E07 : Le joueur peut libérer ou abandonner volontairement un captif pour libérer de la capacité.
- CAP-E08 : Les captifs transportés n'occupent pas les quatre places des combattants actifs.
- CAP-E09 : La compagnie peut poursuivre son expédition avec des captifs.
- CAP-E10 : Les captifs restent exposés aux conséquences pertinentes des rencontres.
- CAP-E11 : Les risques de transport dépendent de la contention, de l'état du captif et des événements rencontrés.
- CAP-E12 : Les incidents sont évalués lors de transitions ou d'événements pertinents, sans simulation continue obligatoire.
- CAP-E13 : Les incidents peuvent affecter la contention, l'intégrité du captif ou les moyens de transport.
- CAP-E14 : Aucun tirage d'incident déclenché par la simple consultation de la carte.
- CAP-E15 : Le joueur est informé des risques connus et des conséquences effectivement survenues.
- CAP-E16 : Une retraite du combat ne garantit pas la conservation de tous les captifs.
- CAP-E17 : Un Game Over ne transfère pas automatiquement les captifs à la Guilde.
- CAP-E18 : L'arrivée effective d'un captif éligible dans un état compatible déclenche le processus prévu par V7.60 et V7.69, s'il est conservé pour recrutement.
- CAP-E19 : Les captifs perdus ou libérés conservent leur identité et leur historique, conformément aux règles de persistance.
- CAP-E20 : Les incidents, transferts et changements de possession sont sauvegardés sans duplication ni nouveau tirage.

Capacité initiale, équipements, coûts, probabilités et conservation lors de retraite ouverts. Bloc 12.2 reste applicable aux héros. Aucun test runtime. Audit transversal à effectuer.


### Bloc 12.4 — Réconciliation transversale AUD-CAP (27 novembre 2026)

Clarifications documentaires, sans nouvel arbitrage :

- AUD-CAP-01 : CAP-B01/B05/B11 et CAP-D02/D03/D12 distinguent retrait hostile actif et créneau d'initiative conservé pour une tentative admissible de libération, sans renouvellement du PA ou du tour.
- AUD-CAP-02 : CAP-B01 à B03 et FORM-07/13 à 19 restent conjointement applicables : le captif demeure physiquement présent ; tout resserrement applicable respecte les segments accessibles, l'ordre relatif, les obstacles et l'initiative. Le déclencheur précis en cas de capture reste à préciser si nécessaire ; aucune disparition ou translation automatique du captif n'est ajoutée.
- AUD-CAP-03 : CAP-B06/B07/B09 et CAP-D14 préservent les afflictions, blessures et états critiques selon leurs règles propres ; MORT et ARCH-12 restent applicables.
- AUD-CAP-06 : CAP-E16 ne garantit pas la conservation des captifs lors d'une retraite ; RET-14 conserve la confirmation des abandons prévisibles ou nouvellement nécessaires et les conséquences déjà subies. L'application détaillée aux captifs et les conditions de conservation restent ouvertes ; aucune extension de RET-05 au transport des captifs ennemis.

Arbitrages ouverts, non validés : AUD-CAP-04 (défenses préparées et interceptions, DEF-02/04/11 à 15/18), AUD-CAP-05 (liens d'invocation et possession, INV-01/11 à 20 et ARCH-12.5), AUD-CAP-07 (perte de capacité, CAP-E05 à E07/E13). AUD-CAP-08 : dépendance explicite du bloc 12.5, conditions de fin de combat lorsque le dernier hostile est capturé et susceptible de se libérer. Aucun choix anticipé.

Audit non clos ; aucun test runtime ni nouvel arbitrage validé. V7.64 original et conformité verbatim des décisions restent à vérifier.


### Bloc 12.4 — CAP-F : défenses contextuelles (27 novembre 2026)

**VALIDÉ EN CONCEPTION : option D et CAP-F01 à CAP-F12.** Accord explicite : « Je valide l'option D et les douze règles CAP-F01 à CAP-F12. Enregistre-les dans la PR #665, vérifie les contrôles et passe à AUD-CAP-05. »

- CAP-F01 : Distinguer les défenses passives et actives.
- CAP-F02 : Conserver les protections passives encore fonctionnelles.
- CAP-F03 : La capture n'annule pas systématiquement les défenses préparées.
- CAP-F04 : Vérifier leur compatibilité au moment du déclenchement.
- CAP-F05 : Prendre en compte les blessures, amputations et entraves.
- CAP-F06 : Interdire les interceptions physiques incompatibles avec la contention.
- CAP-F07 : Autoriser les protections à distance encore fonctionnelles selon leurs propriétés.
- CAP-F08 : Interdire tout déclenchement offensif ordinaire du captif.
- CAP-F09 : Ne rembourser aucun PA déjà dépensé pour une préparation devenue inutilisable.
- CAP-F10 : Respecter les durées et limites initiales des préparations.
- CAP-F11 : Une libération ne renouvelle aucune préparation expirée ni aucun PA.
- CAP-F12 : Sauvegarder les états défensifs et leurs conséquences sans duplication ni nouveau tirage.

AUD-CAP-04 résolu en conception ; DEF, CAP, INIT et ARCH-12 restent applicables. Aucun test runtime ni validation technique. AUD-CAP-05 reste ouvert.


### Bloc 12.4 — CAP-G : invocations et possessions (27 novembre 2026)

**VALIDÉ EN CONCEPTION : option D et CAP-G01 à CAP-G20.** Accord explicite : « Je valide l'option D et les vingt règles CAP-G01 à CAP-G20. Enregistre-les dans la PR #665, vérifie les contrôles et passe à AUD-CAP-06. »

- CAP-G01 : Distinguer capture, invocation, contrôle et possession.
- CAP-G02 : Évaluer individuellement l'éligibilité de chaque entité à la capture.
- CAP-G03 : Respecter intégralement les restrictions ARCH-07.
- CAP-G04 : La capture d'un invocateur n'entraîne pas automatiquement celle de ses invocations.
- CAP-G05 : La capture d'une invocation n'entraîne pas automatiquement celle de son invocateur.
- CAP-G06 : Le maintien d'un lien de contrôle dépend de ses propriétés et des capacités réelles des entités concernées.
- CAP-G07 : Un captif ne peut pas contourner ses restrictions offensives en donnant de nouveaux ordres à une invocation.
- CAP-G08 : Les ordres antérieurs peuvent persister lorsque les propriétés du contrôle le permettent.
- CAP-G09 : Les invocations semi-autonomes peuvent poursuivre leurs comportements compatibles.
- CAP-G10 : Les invocations indépendantes conservent leurs capacités d'action propres.
- CAP-G11 : Une manifestation temporaire peut disparaître lorsque ses conditions de maintien ne sont plus satisfaites.
- CAP-G12 : Distinguer disparition, révocation, libération, capture et mort définitive.
- CAP-G13 : La capture d'un corps possédé ne garantit pas celle de l'entité qui le possède.
- CAP-G14 : Une capture simultanée du corps et de l'entité exige une méthode compatible et une éligibilité vérifiée pour chacun.
- CAP-G15 : Une rupture de possession peut intervenir selon les propriétés du lien et de la méthode employée.
- CAP-G16 : Aucun renouvellement artificiel des PA, des tours ou des durées de contrôle.
- CAP-G17 : Aucun effacement des blessures, afflictions ou états persistants lors d'un changement de contrôle.
- CAP-G18 : Conserver la responsabilité causale des actions conformément à ARCH-12.5.
- CAP-G19 : Aucun recrutement automatique d'une invocation par le seul recrutement de son maître.
- CAP-G20 : Sauvegarder les identités, liens, états, captures et conséquences sans duplication ni nouveau tirage au rechargement.

AUD-CAP-05 résolu en conception ; INV, ARCH-07, ARCH-12.5, CAP, INIT et V8.3 restent applicables. Aucun test runtime ni validation technique. AUD-CAP-06 reste ouvert.


### Bloc 12.4 — CAP-HUB : transfert automatique après victoire (27 novembre 2026)

**VALIDÉ EN CONCEPTION — préséance normative sur toute clause incompatible antérieure.** Accords directs : « Tous les captifs sont envoyés au hub à la fin du combat » puis « Je valide l'option A pour le transfert automatique des captifs au hub. Réconcilie toutes les règles concernées. »

- Tous les captifs encore détenus à la fin d'un combat victorieux sont automatiquement transférés au hub (Guilde). Aucun transfert automatique lors d'une retraite, défaite ou Game Over.
- Aucun transport de captifs par la compagnie entre combats ; aucune capacité, équipement, surveillance ou incident de transport en exploration requis pour ce transfert. La compagnie peut poursuivre l'expédition sans retour obligatoire au hub.
- Capture, sécurisation, évasion, blessures, défenses et liens de contrôle restent régis par CAP-A/B/C/D/F/G jusqu'au transfert. CAP-C11 reste applicable à la sécurisation elle-même.
- Le transfert ne constitue pas un recrutement immédiat. ARCH-07, V7.59/60/69, conditions de détention au hub, prise en charge et délai de recrutement restent applicables ; capacité de détention au hub distincte de l'ancienne capacité de transport. Articulation d'une éventuelle saturation du hub avec le transfert de tous les captifs à préciser, sans exception implicite.
- ARCH-09 : équipements suivant leur détenteur réel ; aucun transfert automatique au coffre, aucun transfert des objets déjà retirés. V8.3 : transfert transactionnel exactement une fois, sans duplication, nouveau tirage, guérison ou résurrection implicite. Bloc 12.2 et RET restent inchangés pour les héros ; aucune extension de ce transfert à ceux-ci ou au butin.

**Table de préséance CAP-E (texte historique conservé, non applicable en cas de contradiction) :**
- E01–E06 : remplacées pour la capacité et les moyens de transport des captifs.
- E07 : libération/abandon volontaire conservé selon les règles applicables ; motif de libération de capacité de transport supprimé.
- E08 : exclusion des captifs des quatre combattants actifs conservée, indépendamment du transport.
- E09 : poursuite d'expédition conservée, sans captifs transportés.
- E10–E13 : supprimées pour les incidents et l'exposition des captifs en exploration après victoire ; effets et ruptures pendant combat conservés selon CAP-B/C/D.
- E14 : aucun tirage à la consultation de carte conservé ; aucun incident de transport en exploration à tirer.
- E15 : information sur risques et conséquences applicables conservée.
- E16 : remplacée par absence de transfert automatique lors de retraite ; devenir local précis des captifs restant à déterminer.
- E17 : conservée, étendue explicitement à la défaite et à la retraite.
- E18 : arrivée effective par transfert victorieux ; recrutement éligible selon V7.60/69, sans intégration immédiate.
- E19–E20 : conservées pour identité, historique et persistance transactionnelle.

**Préséance historique :** V7.58 règles 1–4, 6, 8–11 et 14 révisées uniquement pour le transport en exploration, l'interdiction de transfert automatique après victoire et les paramètres associés ; contention tactique, information, libération, identité et conséquences compatibles conservées. Règles 5, 7, 12, 13 conservées (retour des héros distinct ; pas de transfert automatique en défaite/Game Over). V7.60/69 : extraction éligible satisfaite par arrivée effective au hub après victoire, sans risque de transport en exploration. Les références antérieures à V7.58, notamment ARCH-07/09/10, et la synthèse initiale du bloc 12.4 sont historiques pour leurs clauses contraires ; possession réelle et restrictions NG+ inchangées.

**Audit :** AUD-CAP-06 : absence de transfert automatique lors de retraite validée ; proposition CAP-H non validée abandonnée pour le transport pendant retraite, sort local des captifs à arbitrer séparément. AUD-CAP-07 : hors périmètre pour perte de capacité de transport en exploration ; ne pas réintroduire ce système. AUD-CAP-08 : bloc 12.5 doit définir la victoire et l'ordre de résolution des évasions, effets critiques et transfert, sans anticiper cet arbitrage. AUD-CAP-02 réserve sur déclencheur du resserrement conservée. Aucun nouveau choix sur saturation du hub, mort simultanée, devenir local après retraite/défaite ou mécanisme narratif de transfert.

Contrôles à réaliser : victoire avec zéro/un/plusieurs captifs, évasion avant victoire, retraite/défaite/Game Over sans transfert automatique, persistance de possession et état, restriction NG+, reprise transactionnelle sans duplication, saturation du hub et ordre de fin de combat après arbitrage. Aucun test runtime ni assurance indépendante MC-007 exécutés.


### Bloc 12.4 — CAP-J : accueil et détention au hub (27 novembre 2026)

**VALIDÉ EN CONCEPTION : option D et CAP-J01 à CAP-J20.** Accord explicite : « Je valide l'option D et les vingt règles CAP-J01 à CAP-J20. Enregistre-les dans la PR #665, vérifie les contrôles et poursuis les arbitrages restants. »

- CAP-J01 : Tous les captifs encore détenus après une victoire sont transférés au hub.
- CAP-J02 : Aucune saturation des installations ne bloque leur transfert.
- CAP-J03 : Distinguer accueil, détention spécialisée et réserves de combattants.
- CAP-J04 : La capacité d'accueil ne possède aucune limite bloquante.
- CAP-J05 : Les installations spécialisées possèdent une capacité limitée et évolutive.
- CAP-J06 : Adapter les installations à la nature des créatures.
- CAP-J07 : Prévoir un accueil provisoire compatible lorsque les installations sont saturées.
- CAP-J08 : Aucun abandon ou décès automatique pour manque de place.
- CAP-J09 : Aucun remplacement obligatoire d'un captif existant.
- CAP-J10 : Le délai de recrutement commence après l'arrivée effective au hub.
- CAP-J11 : L'accueil provisoire ne suspend pas la progression normale du recrutement.
- CAP-J12 : Les installations spécialisées peuvent accélérer le recrutement selon leurs propriétés.
- CAP-J13 : Respecter le délai maximal fini prévu par V7.69.
- CAP-J14 : Les améliorations du hub peuvent augmenter les capacités spécialisées.
- CAP-J15 : Le joueur peut réaffecter les captifs aux installations compatibles.
- CAP-J16 : Les soins et recherches restent soumis à leurs règles propres.
- CAP-J17 : Informer le joueur des capacités, occupations et délais de recrutement.
- CAP-J18 : Conserver les possibilités volontaires de libération ou de remise à la recherche.
- CAP-J19 : Les capacités des réserves de combattants restent distinctes des capacités de détention.
- CAP-J20 : Sauvegarder les arrivées, affectations et progressions sans duplication ni nouveau tirage.

Préséance : CAP-HUB, V7.59/60/69 et V8.3 réconciliés ; saturation du hub résolue en conception par accueil non bloquant, sans réintroduire le transport. Paramètres et modalités matérielles ouverts. CAP-I non validé ; AUD-CAP-02 et AUD-CAP-08 restent ouverts. Aucun test runtime ni assurance indépendante MC-007.


### Bloc 12.4 — CAP-I : devenir local des captifs (27 novembre 2026)

**VALIDÉ EN CONCEPTION : option D et CAP-I01 à CAP-I16.** Accord explicite : « Je valide l'option D et les seize règles CAP-I01 à CAP-I16 ainsi que l'option D et les douze règles CAP-K01 à CAP-K12. Enregistre les décisions sélectionnées dans la PR #665, vérifie les contrôles et poursuis l'audit transversal du bloc 12.4. »

- CAP-I01 : Aucun transfert automatique des captifs après retraite, défaite ou Game Over.
- CAP-I02 : Les captifs non transférés restent initialement sur le lieu du combat.
- CAP-I03 : Aucun abandon ne provoque automatiquement une libération.
- CAP-I04 : Aucun abandon ne provoque automatiquement un décès.
- CAP-I05 : Les contentions encore fonctionnelles restent applicables.
- CAP-I06 : Une évasion reste possible selon les propriétés réelles de la contention et du captif.
- CAP-I07 : Une intervention extérieure compatible peut libérer un captif.
- CAP-I08 : Les blessures, afflictions et états critiques restent soumis à leurs règles propres.
- CAP-I09 : Les équipements restent soumis aux règles de possession réelle.
- CAP-I10 : Informer le joueur avant une retraite volontaire que les captifs ne seront pas transférés au hub.
- CAP-I11 : Aucun recrutement déclenché par la seule capture suivie d'une retraite ou d'une défaite.
- CAP-I12 : Une créature retrouvée conserve son identité, son historique et ses particularités persistantes.
- CAP-I13 : Les évolutions hors combat sont résolues aux événements et transitions pertinents, sans simulation continue obligatoire.
- CAP-I14 : Une nouvelle capture reste possible si les conditions d'éligibilité sont satisfaites.
- CAP-I15 : Les Némésis conservent leurs règles spécifiques de persistance et d'évolution.
- CAP-I16 : Sauvegarder les états, événements et conséquences sans duplication, résurrection artificielle ni nouveau tirage au rechargement.

AUD-CAP-06 résolu en conception ; CAP-HUB, RET, ARCH-05/06/07/09 et V8.3 restent applicables. CAP-K approuvé par le même accord mais texte exact à retrouver avant transcription. Aucun test runtime ni assurance indépendante.


### Actualisation des statuts AUD-CAP (27 novembre 2026)

Les mentions historiques « AUD-CAP-06 reste ouvert » et « CAP-I non validé » sont obsolètes depuis la validation explicite CAP-I enregistrée au commit ee68587581db9c58a397023de29255aea6676570. AUD-CAP-06 est résolu en conception ; CAP-J est également validé en conception. AUD-CAP-07 est hors périmètre (CAP-HUB). AUD-CAP-02 reste ouvert pour transcription fidèle ou nouvelle validation de CAP-K ; AUD-CAP-08 relève du bloc 12.5. Cette actualisation prévaut sur les anciens statuts sans effacer les preuves historiques. Aucun nouvel arbitrage ni validation technique.


### Bloc 12.4 — CAP-K : capture et formations (27 novembre 2026)

**VALIDÉ EN CONCEPTION : option D et CAP-K01 à CAP-K12 reconstruits, nouvelle validation remplaçant le texte original introuvable.** Accord explicite : « Je valide explicitement la reconstruction de l'option D et des douze règles CAP-K01 à CAP-K12. Enregistre-les dans la PR #665 comme nouvelle validation remplaçant le texte original introuvable, puis exécute l'audit transversal automatisé du bloc 12.4. »

- CAP-K01 : Distinguer retrait hostile actif et retrait physique du champ de bataille.
- CAP-K02 : La capture ne libère pas automatiquement les rangs occupés.
- CAP-K03 : L'encombrement du captif dépend de sa morphologie et de son état réel.
- CAP-K04 : Un captif multirang conserve son identité unique et son occupation physique réelle.
- CAP-K05 : Aucun déplacement automatique du captif du seul fait de sa capture.
- CAP-K06 : Le resserrement reste possible uniquement dans les segments réellement accessibles.
- CAP-K07 : Aucun franchissement artificiel d'un captif constituant un obstacle physique.
- CAP-K08 : Le resserrement reste gratuit et conserve l'ordre relatif des combattants concernés.
- CAP-K09 : Aucun dégât, PA supplémentaire ou renouvellement de tour provoqué automatiquement par le resserrement.
- CAP-K10 : Les modifications simultanées d'occupation sont résolues avant un resserrement unique.
- CAP-K11 : Une libération ne provoque aucun repositionnement ni renouvellement artificiel du tour ; les changements physiques réels restent pris en compte.
- CAP-K12 : Sauvegarder les positions, occupations, contentions et conséquences sans duplication ni nouveau tirage au rechargement.

Fondements : CAP-B01/02/03/12, FORM-07/09/10/13–19, CAP-D10/12/16, INIT-17/20 et AUD-CAP-02. AUD-CAP-02 résolu en conception ; cette décision prévaut sur les mentions antérieures de transcription manquante. AUD-CAP-08 reste réservé au bloc 12.5. Aucun test runtime ni assurance indépendante à ce stade.


### Index de lecture consolidé du bloc 12.4 (27 novembre 2026)

Les clauses historiques de transport dans ARCH-07 (extension capture), ARCH-09 (réconciliation V7.58), et la synthèse initiale du bloc 12.4 ne sont plus normatives pour le transport en exploration : appliquer CAP-HUB et CAP-J. Les restrictions NG+ et la possession réelle demeurent inchangées. Les réserves de CAP-HUB sur la saturation, le devenir local et le resserrement sont résolues respectivement par CAP-J, CAP-I et CAP-K. Les autres réserves, notamment AUD-CAP-08 et l'ordre de résolution de fin de combat, restent ouvertes. Aucun nouvel arbitrage.


## Règle permanente de gouvernance — Audit borné et obligation de progression (28 novembre 2026)

**Validée par l'utilisateur.** Un audit doit être limité dans le temps, proportionné aux risques et orienté vers une décision. Il ne doit jamais devenir un chantier permanent qui empêche le projet d'avancer. Cette règle complète la méthode V2.3 sans affaiblir ses garanties critiques.

1. Définir avant chaque audit son périmètre, ses objectifs, ses critères de réussite et ses conditions de clôture.
2. Limiter par défaut l'audit à trois cycles : audit initial et identification des anomalies ; correction et vérification ; contrôle final et décision de clôture.
3. Ne jamais répéter un contrôle réussi sans modification pertinente, nouvelle preuve ou risque identifié.
4. Chaque contrôle supplémentaire doit apporter une garantie nouvelle, mesurable et utile.
5. Classer les anomalies selon leur gravité et leur caractère bloquant.
6. Ne pas empêcher la progression pour des réserves non bloquantes ; les consigner avec leurs conditions de résolution.
7. Si une anomalie bloquante persiste après trois cycles, changer de méthode, isoler le problème ou solliciter un arbitrage motivé.
8. Ne jamais prolonger automatiquement un audit sans justification documentée.
9. Clôturer dès que les critères d'acceptation sont satisfaits, sans exiger une certitude absolue inaccessible.
10. Ne rouvrir un audit clos qu'en présence d'une modification significative, d'une nouvelle anomalie ou d'une preuve contradictoire.
11. Ne jamais contourner une garantie critique de sécurité, d'intégrité, de sauvegarde ou de conformité pour respecter la limite des trois cycles.
12. Toute clôture débouche sur une décision explicite et la prochaine étape productive.

Application immédiate : dernier cycle documentaire du bloc 12.4 ; consigner les réserves techniques non bloquantes séparément, décider de MC-007 sur preuves, puis poursuivre le bloc 12.5. Cette règle ne constitue pas une clôture automatique de MC-007 ni une validation runtime.


## Bloc 12.5 — Résolution de fin de combat (28 novembre 2026)

**Option D validée explicitement par l'utilisateur :** résolution complète des conséquences engagées avant détermination de l'issue du combat.

- FIN-01 : La neutralisation du dernier hostile actif déclenche une vérification de fin de combat, et non une victoire immédiate.
- FIN-02 : Toute action engagée doit être intégralement résolue avant de déterminer l'issue du combat.
- FIN-03 : Les conséquences simultanées d'une même action sont toutes prises en compte.
- FIN-04 : Les réactions et interruptions valablement déclenchées sont résolues avant la décision finale.
- FIN-05 : Les afflictions arrivées à leur moment normal de résolution sont appliquées.
- FIN-06 : Aucun effet différé n'est artificiellement accéléré pour terminer le combat.
- FIN-07 : Aucun round supplémentaire n'est imposé uniquement pour confirmer une victoire.
- FIN-08 : Aucun nouveau PA ni renouvellement artificiel de tour n'est accordé pendant la résolution finale.
- FIN-09 : Les états critiques, incapacités et décès sont déterminés conformément aux règles MORT.
- FIN-10 : Les captifs restent soumis aux propriétés réelles de leurs contentions jusqu'à leur transfert effectif.
- FIN-11 : Une évasion valablement déclenchée avant la confirmation de victoire doit être résolue.
- FIN-12 : Si un hostile retrouve une capacité d'opposition active, les conditions de victoire sont réévaluées.
- FIN-13 : Aucun tirage supplémentaire d'évasion, de survie ou d'affliction n'est effectué uniquement parce que le combat se termine.
- FIN-14 : Une victoire exige que les conditions de réussite de la rencontre soient satisfaites.
- FIN-15 : La défaite prévaut si les conditions de défaite sont effectivement réunies à l'issue de la résolution complète, même si le dernier hostile a été éliminé.
- FIN-16 : Les invocations, possessions et contrôles sont traités selon leurs propriétés réelles et leurs règles spécifiques.
- FIN-17 : Le transfert automatique des captifs au hub intervient uniquement après confirmation de la victoire.
- FIN-18 : Les blessures, afflictions et états persistants ne disparaissent pas automatiquement à la fin du combat.
- FIN-19 : Les récompenses, crédits, équipements et conséquences sont attribués selon les règles de causalité et de possession réelle.
- FIN-20 : La résolution finale et ses conséquences sont sauvegardées de manière atomique, sans duplication, nouveau tirage ou double attribution.

AUD-CAP-08 résolu en conception. Les priorités propres des réactions et interruptions restent applicables. Aucun test runtime ni autorisation d'implémentation ; réserves MC-007 maintenues.


## Persistance et évolution du monde — PER (28 novembre 2026)

**Option C explicitement validée par l'utilisateur : persistance hybride et évolution contextuelle.** Les conséquences sont conservées, mais le monde évolue selon ses propres règles physiques, écologiques, temporelles et narratives.

- PER-01 : Le monde conserve les conséquences réelles des actions du joueur.
- PER-02 : Quitter une zone ne provoque aucune réinitialisation automatique.
- PER-03 : Les cadavres persistent selon leur nature et leur environnement.
- PER-04 : La décomposition dépend des propriétés physiques, biologiques ou surnaturelles.
- PER-05 : Certaines créatures peuvent consommer, déplacer ou transformer des cadavres.
- PER-06 : Les équipements abandonnés persistent selon leur état et leur environnement.
- PER-07 : Les objets ordinaires peuvent être récupérés, déplacés, dégradés ou détruits par des événements compatibles.
- PER-08 : Aucun objet unique ne peut être dupliqué par régénération.
- PER-09 : Les ennemis survivants conservent leur identité et leurs conséquences persistantes.
- PER-10 : Aucun ennemi définitivement mort ne ressuscite par simple régénération.
- PER-11 : De nouveaux ennemis peuvent coloniser les zones libérées.
- PER-12 : Le renouvellement des populations respecte la cohérence écologique et territoriale.
- PER-13 : Les Némésis conservent leurs règles spécifiques.
- PER-14 : Les captifs abandonnés suivent les règles CAP-I.
- PER-15 : Les ressources renouvelables suivent les règles temporelles V5.1.
- PER-16 : Les événements majeurs peuvent transformer durablement une région.
- PER-17 : Les évolutions hors présence du joueur sont résolues aux transitions et événements pertinents, sans simulation continue obligatoire.
- PER-18 : Les transformations préservent les contraintes narratives et les accès obligatoires.
- PER-19 : Le joueur reçoit les informations accessibles concernant les transformations du monde.
- PER-20 : Les transformations sont sauvegardées sans duplication, réinitialisation artificielle ni nouveau tirage au rechargement.

Validation de conception uniquement. Aucun barème temporel, algorithme ou test runtime validé par cette décision.


## Horloge du monde — TEM (28 novembre 2026)

**Option C explicitement validée par l'utilisateur : temps hybride.**

- TEM-01 : Une horloge mondiale commune régit le temps du jeu.
- TEM-02 : Le temps s'écoule continuellement pendant l'exploration active.
- TEM-03 : Le temps des combats dépend des rounds résolus.
- TEM-04 : Le temps de réflexion du joueur en combat n'affecte pas l'horloge mondiale.
- TEM-05 : La pause suspend l'écoulement du temps.
- TEM-06 : Les menus consultatifs suspendent le temps, sauf situation explicitement non interruptible.
- TEM-07 : La navigation active dans le hub fait avancer le temps.
- TEM-08 : Les activités du hub peuvent posséder une durée propre.
- TEM-09 : Le repos peut accélérer l'écoulement du temps.
- TEM-10 : L'attente volontaire est possible dans les lieux compatibles.
- TEM-11 : Le joueur est informé des conséquences prévisibles d'une attente prolongée.
- TEM-12 : Les déplacements rapides éventuels possèdent une durée cohérente.
- TEM-13 : Les régions partagent la même chronologie mondiale.
- TEM-14 : Les dimensions altérées peuvent posséder des règles temporelles spécifiques.
- TEM-15 : Aucun temps ne s'écoule lorsque le jeu est fermé.
- TEM-16 : Les événements temporisés progressent selon leur horloge applicable.
- TEM-17 : Le temps écoulé ne suffit pas à contourner les conditions spécifiques de renouvellement ou de recrutement.
- TEM-18 : Les événements simultanés respectent leurs dépendances causales.
- TEM-19 : L'horloge et les échéances sont conservées dans la sauvegarde.
- TEM-20 : Aucun rechargement ne provoque d'avancement temporel supplémentaire ni de nouveau tirage.

Complète PER, V5.1 et ARCH-02. Durées et coefficients ouverts ; aucun test runtime ni autorisation d'implémentation.


## Évolution écologique et repeuplement — ECO (28 novembre 2026)

**Option C explicitement validée par l'utilisateur : évolution écologique et territoriale hybride.**

- ECO-01 : Chaque région possède des populations compatibles avec son environnement.
- ECO-02 : Chaque espèce possède des conditions d'habitat propres.
- ECO-03 : Les populations peuvent évoluer selon les ressources et les dangers disponibles.
- ECO-04 : Les relations de prédation, compétition, coopération et parasitisme peuvent influencer les populations.
- ECO-05 : Les créatures peuvent migrer entre territoires accessibles et compatibles.
- ECO-06 : Une zone libérée peut être colonisée par une autre population.
- ECO-07 : Aucun ennemi mort définitivement ne réapparaît sous la même identité par simple renouvellement.
- ECO-08 : Les nouveaux individus possèdent une identité distincte.
- ECO-09 : Les populations peuvent diminuer, augmenter ou disparaître localement.
- ECO-10 : La destruction d'un repaire peut réduire durablement la présence d'une population.
- ECO-11 : Les repaires peuvent être reconstruits ou remplacés lorsque les conditions le permettent.
- ECO-12 : Les factions intelligentes peuvent conquérir, défendre ou abandonner des territoires.
- ECO-13 : Les créatures surnaturelles suivent leurs propriétés propres, sans obligation biologique universelle.
- ECO-14 : Les événements majeurs peuvent modifier durablement les équilibres régionaux.
- ECO-15 : Les conséquences des actions du joueur influencent les évolutions futures.
- ECO-16 : Les populations respectent des limites compatibles avec leur environnement et les contraintes de génération.
- ECO-17 : Les ennemis uniques, boss et Némésis conservent leurs règles particulières.
- ECO-18 : Les renouvellements respectent les conditions d'ARCH-02, PER et TEM.
- ECO-19 : Les changements significatifs peuvent être découverts par les observations, indices et connaissances accessibles au joueur.
- ECO-20 : Les évolutions confirmées sont sauvegardées sans duplication ni nouveau tirage au rechargement.

Paramètres numériques, fréquences de migration, densités et modèles propres aux espèces ouverts. Validation de conception uniquement ; aucun test runtime ni autorisation d'implémentation.


## Devenir des dépouilles et équipements — DEP (28 novembre 2026)

**Option C explicitement validée par l'utilisateur : évolution contextuelle.** Accord sur DEP-01 à DEP-19, puis validation explicite de DEP-20 le 28 novembre 2026.

- DEP-01 : Chaque dépouille conserve une identité liée à l'individu décédé.
- DEP-02 : La mort définitive reste irréversible, indépendamment du devenir du corps.
- DEP-03 : La décomposition dépend de la nature physique, biologique ou surnaturelle de la dépouille.
- DEP-04 : Les conditions environnementales peuvent accélérer, ralentir ou empêcher la décomposition.
- DEP-05 : Certaines dépouilles peuvent se transformer en ossements ou autres vestiges.
- DEP-06 : Les créatures compatibles peuvent consommer tout ou partie d'une dépouille.
- DEP-07 : Les créatures peuvent déplacer des dépouilles selon leurs capacités et comportements.
- DEP-08 : Les dépouilles des héros ne peuvent pas être rapportées au hub.
- DEP-09 : Une réanimation hostile ne restaure ni l'identité jouable ni la progression du héros décédé.
- DEP-10 : La disparition d'une dépouille ne provoque pas automatiquement celle de ses équipements.
- DEP-11 : Les équipements suivent leur détenteur ou leur emplacement réel.
- DEP-12 : Les créatures compatibles peuvent piller des équipements accessibles.
- DEP-13 : Un équipement pillé peut être retrouvé auprès de son nouveau détenteur ou à son emplacement ultérieur.
- DEP-14 : Les objets peuvent se dégrader selon leurs matériaux, propriétés et conditions environnementales.
- DEP-15 : Les objets uniques respectent leurs règles spécifiques de conservation et de destruction.
- DEP-16 : Les vestiges peuvent fournir des indices sur les événements survenus dans la zone.
- DEP-17 : Les transformations des dépouilles suivent TEM et les événements écologiques admissibles.
- DEP-18 : Les évolutions hors présence du joueur sont résolues sans simulation permanente obligatoire.
- DEP-19 : La régénération procédurale respecte les conséquences persistantes
- DEP-20 : Les transformations des dépouilles et les changements de possession, de dégradation ou de destruction des équipements sont sauvegardés de manière atomique, sans duplication, réapparition artificielle ni nouveau tirage au rechargement.

Complète ARCH-09/10, FORM, bloc 12.2, PER, TEM et ECO. Aucun changement moteur ni test runtime.


## Régénération des ressources et réapprovisionnement — RES (28 novembre 2026)

**Option C explicitement validée par l'utilisateur : régénération hybride, différenciée et contextuelle.** Six catégories validées : ressources biologiques (croissance, climat, biome) ; minérales (réserves, accessibilité, propriétés du gisement) ; animales (populations et dépouilles) ; surnaturelles (propriétés particulières) ; réserves et coffres (catégorie et contexte territorial) ; ressources et objets uniques (aucun renouvellement ordinaire).

- RES-01 : Chaque ressource appartient à une catégorie déterminant ses conditions de renouvellement.
- RES-02 : Les ressources biologiques se régénèrent selon leurs propriétés et le temps du jeu.
- RES-03 : Les conditions environnementales influencent la croissance et la disponibilité des ressources.
- RES-04 : Une ressource biologique peut être temporairement ou durablement épuisée.
- RES-05 : Les gisements minéraux possèdent des réserves propres.
- RES-06 : Un gisement épuisé ne se reconstitue pas automatiquement par simple passage du temps.
- RES-07 : De nouveaux gisements peuvent devenir accessibles à la suite de transformations compatibles du monde.
- RES-08 : Les ressources animales dépendent des populations, des créatures et des dépouilles réelles.
- RES-09 : Les ressources surnaturelles suivent leurs propriétés spécifiques.
- RES-10 : Les coffres renouvelables sont distingués des coffres uniques et narratifs.
- RES-11 : Le réapprovisionnement ordinaire des coffres respecte les conditions d'ARCH-02.
- RES-12 : Le contenu renouvelable dépend du contexte, de la région et de la nature du coffre.
- RES-13 : Les récompenses uniques déjà obtenues ne peuvent pas être générées une seconde fois par renouvellement ordinaire.
- RES-14 : Les objets abandonnés ne sont pas assimilés automatiquement à des ressources renouvelables.
- RES-15 : Les événements majeurs peuvent modifier durablement la disponibilité des ressources.
- RES-16 : Les évolutions écologiques peuvent influencer l'abondance des ressources.
- RES-17 : Les récoltes partielles conservent les quantités restantes réellement disponibles.
- RES-18 : Aucun changement de mission, aller-retour ou rechargement ne provoque artificiellement un renouvellement.
- RES-19 : Le joueur peut obtenir des informations sur la disponibilité et les conditions de renouvellement des ressources.
- RES-20 : Les quantités, récoltes, échéances et résultats de renouvellement sont sauvegardés de manière atomique, sans duplication ni nouveau tirage au rechargement.

Complète V5.0, V5.1, ARCH-02, PER, TEM, ECO et DEP. Durées, quantités, probabilités et fréquences ouvertes. Aucun test runtime ni autorisation d'implémentation.


## Transformations physiques des donjons — STR (28 novembre 2026)

**Option C explicitement validée par l'utilisateur : persistance structurelle contextuelle.**

- STR-01 : Les structures persistantes possèdent une identité distincte de leur position dans la carte procédurale.
- STR-02 : Les transformations physiques possèdent une cause identifiable.
- STR-03 : Les transformations peuvent être temporaires ou permanentes.
- STR-04 : Les portes et mécanismes conservent leur état tant qu'aucun événement compatible ne le modifie.
- STR-05 : Les structures détruites ne sont pas automatiquement restaurées lors d'une nouvelle expédition.
- STR-06 : Une structure peut être réparée, reconstruite ou remplacée lorsque les conditions le permettent.
- STR-07 : Les obstacles physiques peuvent apparaître, disparaître ou évoluer selon le contexte.
- STR-08 : Les pièges déclenchés conservent leur état réel.
- STR-09 : Un piège ne peut être réarmé que selon ses propriétés ou une intervention compatible.
- STR-10 : La découverte d'un passage secret reste distincte de son état d'ouverture.
- STR-11 : Les connaissances acquises sur les structures et passages sont conservées.
- STR-12 : Les renseignements géographiques peuvent devenir obsolètes après une transformation.
- STR-13 : Les factions et créatures peuvent modifier leur environnement selon leurs capacités.
- STR-14 : Les phénomènes naturels et surnaturels peuvent transformer les structures.
- STR-15 : Les architectures impossibles et dimensions altérées suivent leurs propriétés spécifiques.
- STR-16 : La recomposition procédurale respecte les transformations persistantes et leurs conséquences.
- STR-17 : Les transformations ne doivent pas dupliquer ni supprimer arbitrairement les personnages, dépouilles ou objets persistants.
- STR-18 : Chaque transformation respecte les contraintes narratives et les contrôles de validité V7.38.
- STR-19 : Les changements significatifs sont révélés selon les connaissances et observations accessibles au joueur.
- STR-20 : Les transformations et leurs conséquences sont sauvegardées de manière atomique, sans duplication, annulation artificielle ni nouveau tirage au rechargement.

Complète ARCH-03, V7.43, V7.29, V7.38 et PER. Aucun test runtime ni autorisation d'implémentation.


## Évolution des événements du monde — EVT (28 novembre 2026)

**Option C explicitement validée par l'utilisateur : événements scénarisés, contextuels et émergents sous contraintes.** Huit familles validées : politiques et territoriaux ; écologiques ; naturels ; surnaturels ; économiques ; individuels ; narratifs ; consécutifs aux actions du joueur.

- EVT-01 : Chaque événement possède une identité, une catégorie et une origine identifiable.
- EVT-02 : Les événements peuvent être scénarisés, contextuels ou émergents.
- EVT-03 : Chaque événement possède des conditions de déclenchement propres.
- EVT-04 : Le déclenchement respecte l'état effectif du monde.
- EVT-05 : Les événements temporisés utilisent les horloges définies par TEM.
- EVT-06 : Les événements peuvent se produire indépendamment de la présence du joueur.
- EVT-07 : Les actions du joueur peuvent déclencher, empêcher ou modifier des événements.
- EVT-08 : Les événements peuvent provoquer d'autres événements selon des relations causales identifiables.
- EVT-09 : Les événements incompatibles sont arbitrés selon leurs dépendances et contraintes.
- EVT-10 : Les événements peuvent être locaux, régionaux, interrégionaux ou mondiaux.
- EVT-11 : Les conséquences peuvent être immédiates, différées, temporaires ou permanentes.
- EVT-12 : Les événements peuvent évoluer, être interrompus ou prendre fin selon leurs conditions propres.
- EVT-13 : Les événements uniques ne peuvent pas être répétés artificiellement.
- EVT-14 : Les événements récurrents respectent leurs conditions de renouvellement.
- EVT-15 : Les conséquences narratives et les objectifs obligatoires respectent les contraintes de V7.38.
- EVT-16 : Les événements respectent les règles particulières des Némésis, boss et personnages uniques.
- EVT-17 : Les chaînes d'événements possèdent des limites empêchant les boucles infinies et les répétitions artificielles.
- EVT-18 : Le joueur découvre les événements selon ses observations, renseignements et connaissances accessibles.
- EVT-19 : Les événements significatifs et leurs conséquences conservent une trace historique consultable selon les connaissances du joueur.
- EVT-20 : Les événements, leurs états, leurs relations causales et leurs conséquences sont sauvegardés de manière atomique, sans duplication ni nouveau tirage au rechargement.

Complète ARCH-11, ARCH-12, V7.38, V7.43 et PER/TEM/ECO/DEP/RES/STR. Fréquences, probabilités, priorités détaillées et limites numériques ouvertes. Aucun test runtime ni autorisation d'implémentation.


## Simulation hors présence du joueur — SIM (28 novembre 2026)

**Option C explicitement validée par l'utilisateur : simulation hybride événementielle à plusieurs niveaux de détail.** Quatre niveaux : N1 simulation locale active (déplacements, combats, interactions et comportements détaillés) ; N2 simulation locale simplifiée (zones proches ou directement liées, interactions et déplacements pertinents) ; N3 simulation régionale événementielle (populations, factions, Némésis, ressources et transformations) ; N4 simulation mondiale abstraite (événements majeurs, échéances et conséquences interrégionales sans calcul individuel permanent).

- SIM-01 : Le monde utilise plusieurs niveaux de détail de simulation.
- SIM-02 : La zone occupée par le joueur bénéficie d'une simulation locale détaillée.
- SIM-03 : Les zones proches ou directement liées peuvent utiliser une simulation simplifiée.
- SIM-04 : Les régions éloignées évoluent principalement par simulation événementielle.
- SIM-05 : Les évolutions mondiales peuvent être représentées de manière abstraite.
- SIM-06 : Les niveaux de simulation dépendent de la proximité, de la pertinence et de l'importance des événements.
- SIM-07 : Le changement de niveau de simulation ne modifie pas arbitrairement l'état réel du monde.
- SIM-08 : Les identités et conséquences persistantes sont conservées à tous les niveaux.
- SIM-09 : Les évolutions différées respectent l'horloge mondiale et les règles TEM.
- SIM-10 : Les événements hors présence du joueur sont résolus selon leurs échéances et dépendances causales.
- SIM-11 : Les événements déjà résolus ne sont jamais recalculés comme de nouveaux événements.
- SIM-12 : Une zone est actualisée avant que le joueur puisse interagir avec son nouvel état.
- SIM-13 : Les interactions entre régions respectent les capacités, déplacements et contraintes territoriales.
- SIM-14 : Les personnages uniques et Némésis conservent leurs identités, états et positions cohérentes.
- SIM-15 : Les populations ordinaires peuvent être représentées collectivement lorsque leurs identités individuelles ne sont pas nécessaires.
- SIM-16 : Les évolutions différées peuvent être traitées par lots sans modifier leurs conséquences causales.
- SIM-17 : La simulation possède des limites de calcul empêchant les blocages et les chaînes infinies.
- SIM-18 : Les changements de niveau de simulation ne peuvent pas être exploités pour provoquer des renouvellements artificiels.
- SIM-19 : En cas d'échec de résolution, le système préserve le dernier état valide et applique une procédure de reprise sécurisée.
- SIM-20 : Les états, échéances, événements et transitions de simulation sont sauvegardés sans perte, duplication ni nouveau tirage des résultats confirmés.

Budgets processeur, fréquences et seuils ouverts. Aucun test runtime ni autorisation d'implémentation.


## Index de réconciliation PER à SIM — audit cycle 2

Déductions documentaires des validations existantes ; aucune modification des 160 règles ni nouvel arbitrage.

- REC-PER-01 : ARCH-02 prévaut sur les clauses historiques V5.0/V5.1 de renouvellement par nouvelle mission ; RES-11/18 et ECO-18 appliquent cette préséance.
- REC-PER-02 : TEM-05 à TEM-15 résolvent les anciennes questions de V5.1 relatives aux pauses, menus, hub et hors connexion ; durées et coefficients restent ouverts.
- REC-PER-03 : SIM-15 autorise uniquement une abstraction sans effacement des identités exigées par PER-09, ECO-07/08 et SIM-08/14 ; aucun captif, détenteur ou survivant suivi ne perd son identité.
- REC-PER-04 : TEM-14/16 préservent les horloges particulières ; TEM-01/13/18 imposent la cohérence chronologique et causale de leurs interactions. Conversion non arbitrée.
- REC-PER-05 : SIM-10/11/16/17 et EVT-08/09/17 respectent TEM-18 ; aucun traitement par lots ne change les dépendances ni ne rejoue un résultat confirmé.
- REC-PER-06 : DEP-02/09 et ARCH-10 préservent la mort définitive et l'interdiction de recruter le héros réanimé, même en NG+ ; PER-10/ECO-07 interdisent la réapparition par renouvellement.
- REC-PER-07 : CAP-I, CAP-J, FIN-17 et TEM-17 restent applicables : transfert seulement après victoire, recrutement selon ses conditions propres ; aucune progression par simple attente.
- REC-PER-08 : V7.38 et ARCH-03 restent applicables à STR-16/18 et SIM-19 : nouvelle configuration sans perte de conséquences, contrôle avant utilisation, secours validé ou arrêt sécurisé.
- REC-PER-09 : V8.3 s'applique à toutes les transitions persistantes ; aucune nouvelle architecture de sauvegarde ni garantie runtime déduite.


## Réconciliation architecturale — carte à nœuds (28 novembre 2026)

**Architecture active : exploration par grande carte à nœuds ramifiés, retours et chemins cachés ; combats 2D au tour par tour.** Décision n°1 du registre V8.1 conservé, également référencée comme V8.3 n°1. Toute exploration libre 3D isométrique est exclue du périmètre actif et du prototype BOU. Les références artistiques ou ergonomiques historiques ne rétablissent pas ce système.

- PER, ECO, DEP, RES : les lieux, territoires, identités et conséquences persistantes restent applicables à la carte à nœuds et à ses connexions accessibles ; aucune obligation de déplacement libre 3D.
- STR et EVT : les transformations des lieux et structures peuvent affecter l'accessibilité des nœuds et connexions, sous ARCH-03, V7.38 et RET-NAV-01 à 04 ; aucun passage artificiel.
- SIM : les quatre niveaux décrivent le détail logique de simulation, non un rendu spatial 3D ; aucune obligation de simulation physique continue.
- **Articulation TEM-02 — modèle validé explicitement par l'utilisateur le 28 novembre 2026** : consultation des cartes régionales et internes des donjons et réflexion sur l'itinéraire : temps suspendu ; déplacement entre nœuds : temps avance ; récolte : temps avance selon l'action ; interaction avec un lieu : selon sa nature ; événement actif : selon ses règles propres ; attente volontaire : temps avance ; combat : selon les rounds résolus ; menus consultatifs : temps suspendu sauf exception validée. Les vingt règles TEM sont conservées ; les durées, coefficients et modalités techniques restent ouverts.

Les 160 règles restent inchangées. Ces articulations documentaires ne constituent pas une validation de nouveaux mécanismes. BOU-A doit partir de cette architecture ; aucun développement moteur autorisé par cette correction.

**Précision utilisateur :** les donjons disposent eux aussi d'une carte interactive à nœuds. L'exploration interne des donjons n'est pas une exploration libre en 3D. Les règles de génération, de retours, de chemins cachés et de persistance déjà validées restent applicables. Aucun nouveau paramètre de navigation n'est fixé ici.


## Règles cartographiques — diversité régionale (30 novembre 2026)

**VALIDÉ EN CONCEPTION : décision explicitement approuvée par l'utilisateur.** Une région est un territoire géographique, culturel, historique et politique, et non un biome. Un biome peut être prédominant dans une région, sans exclure la diversité environnementale.

1. Une région contient plusieurs biomes.
2. Un même biome peut s'étendre sur plusieurs régions.
3. Une région peut réunir plusieurs influences mythologiques.
4. Les frontières politiques et culturelles ne correspondent pas nécessairement aux frontières naturelles.
5. Les transitions entre biomes doivent être progressives et géographiquement cohérentes.
6. Les créatures sont réparties selon leurs habitats, leur histoire et leurs comportements, pas uniquement leur mythologie d'origine.
7. Les donjons possèdent leur propre diversité architecturale et environnementale.
8. L'ensemble conserve l'identité sino-gothico-dark fantasy de LITD.

Ces règles complètent la réconciliation architecturale du 28 novembre et les contraintes de génération régionale et interne des donjons déjà validées. Elles ne modifient ni la navigation à nœuds, ni la persistance, ni les règles temporelles. Le nombre de régions et de biomes, leurs proportions, leurs frontières, leurs noms et les affectations précises des créatures restent à définir. Les maquettes artistiques ne sont pas validées par cette décision. Modification documentaire uniquement ; aucune validation runtime.

## MAP-PT-001 — Direction artistique et cycles de génération (30 novembre 2026)

**VALIDÉ EN CONCEPTION — décision utilisateur.** La direction artistique cartographique est validée : rendu pictural sombre sino-gothico-dark fantasy, diversité mythologique et architecturale, plusieurs biomes par région, lisibilité des ramifications ; pas de statues monumentales systématiques. La validation de la DA ne vaut pas validation individuelle des maquettes.

- Monde : génération procédurale uniquement au début d'une nouvelle partie ; géographie mondiale conservée pendant la partie.
- Régions et donjons : génération procédurale lors du départ du hub (Guilde) pour une nouvelle quête ou expédition. Un seul tirage par départ, quel que soit le nombre de quêtes acceptées à la Guilde ou associées à une expédition. L'acceptation des quêtes au hub ne déclenche aucun tirage. La génération prend en compte les objectifs obligatoires des quêtes acceptées et leurs prérequis, conformément aux contraintes d'accessibilité déjà validées. Toute quête commencée après le départ utilise les cartes existantes, sans régénération. Tester notamment les départs avec plusieurs quêtes et les déclenchements dupliqués. Le retour seul à la Guilde ne déclenche pas de tirage. Aucun nouveau tirage lors du zoom, de la consultation, du retour en arrière ou du chargement. Préserver les conséquences persistantes et les identités durables.
- Playtest : région de 13 nœuds, donjon de 15 nœuds. Autres cibles expérimentales : régions de 80 et 150, donjons de 60 et 120 nœuds ; aucune taille définitive de production imposée.
- Réseau de navigation indépendant de l'illustration ; zoom et contrôles topologiques à réaliser. Conserver les règles de temps, de retours réels, de brouillard et de chemins secrets.

**Arbitrage utilisateur du 30 novembre 2026 — déclencheur définitif en conception :** le départ de la Guilde pour une quête ou une expédition déclenche la génération régionale et des donjons concernés. Toute quête démarrant après ce départ, y compris une quête secondaire ou imbriquée, conserve la configuration procédurale existante. Cette règle remplace le critère antérieur d'absence de quête ou expédition active. Les transformations légitimes et conséquences persistantes restent applicables. La carte mondiale est générée uniquement au début d'une nouvelle partie. Tester ces invariants. ARCH-01 et ARCH-03 explicités dans ce document ; ARCH-02 conserve ses règles distinctes de renouvellement des rencontres et ressources, sans autoriser de recomposition supplémentaire. V7.19 et V7.24 historiques subordonnées au déclencheur MAP-PT-001. Réconcilier la PR #667 et les autres références historiques avant fusion ; aucun changement moteur ni test runtime dans cet ajout.


## MAP-PT-001 — Références cartographiques et bilan de qualification (30 novembre 2026)

Références approuvées par le porteur du projet : Unexplored (graphes cycliques et obstacles conditionnels), Darkest Dungeon II (lisibilité de la navigation régionale), Slay the Spire (hasard contrôlé), Path of Exile (organisation des grandes cartes). Ces références ne remplacent ni les règles de génération validées ni la direction artistique sino-gothico-dark fantasy. Aucun algorithme propriétaire n'est réputé inspecté ou reproduit.

Bilan expérimental : 180/180 validations contradictoires, 18/18 contrôles de qualification, 10/10 tests topologiques, 10/10 tests de rejeu, 9/9 tests de reconstruction et abandon, diagnostics exacts V1.10 et OPT-04 réussis (run 46500189717). Cinq répétitions, 390 validations principales stables sur le corpus (run 46480484528). Région 150 C4 : 12928 vers 696 états, médianes 760,8 ms vers 71,2 ms. Donjon 120 C4 : 607,2 ms vers 68,1 ms. Ces mesures ne garantissent pas les performances en production. Mesure mémoire région 150 du V1.10 incomplète sous instrumentation.

Candidat expérimental retenu sous réserve : OPT-02 + OPT-04. Dernier contrôle exact combiné ajouté au commit b98e784eb093371a4a1fd080a46f52c1032007a6, résultat encore attendu. Le benchmark historique à 10000 états reste en échec sur deux cas connus ; ne pas assimiler cet échec à une régression nouvelle ni masquer le statut CI. Aucune qualification définitive, fusion ou intégration Godot avant vérification. Pas de nouvelle optimisation sans défaut critique démontré. Après bilan final, passer au générateur procédural et au playtest régional de 13 noeuds. Le V1.10 original et le SaveManager restent inchangés.


### Clôture de la qualification expérimentale MAP-PT-001

Les runs 46503717709 et 46503660831 confirment la concordance exacte des diagnostics sur les trois configurations V1.10, OPT-04 et OPT-02 + OPT-04. Les répétitions 46503717698 et 46503660395 réussissent. Qualification expérimentale close pour le corpus testé ; candidat combiné retenu pour prototype isolé. CI principale toujours en échec sur le budget historique, fusion non autorisée. Aucune garantie universelle ni qualification de production. Prochaine étape : générateur procédural isolé, sans modification Godot ni SaveManager.


### MAP-WORLD — Clôture du prototype logique mondial (1 décembre 2026)

Run 46591601864 : 17/17 tests réussis, trois exports réels de 32 régions (Alpha 40 connexions, Bêta 41, Gamma 38 ; quatre routes fluviales chacun). Archive 15459726043 téléchargée, SHA-256 conforme à GitHub : 835998ee8ab091feeffcca5fc23ae0c47839bb6331a3c6fd69c51577a3f2ea4f. Analyse des JSON : dominantes Alpha forêt 18/plaine 11/montagne 3 ; Bêta forêt 19/marais 8/montagne 3/plaine 2 ; Gamma montagne 13/plaine 12/forêt 7. Littoraux 25/23/27 ; routes fluviales toutes de deux régions. Limites assumées du prototype : grille, littoraux surreprésentés, fleuves courts, palette réduite, pas de validation artistique, Windows ou Godot. Clôture du périmètre logique isolé, sans fusion ni qualification production. Prochaine priorité : générateur régional de 13 noeuds et cycle de départ unique de la Guilde. Aucun raffinement mondial supplémentaire avant playtest sauf défaut bloquant.

### MAP-REGION-01 — Recette logique régionale (1 décembre 2026)

- Workflow MAP-GENERATOR-01 46599889618 : 31/31 tests unitaires, 300/300 validations principales (100 graphes, trois méthodes), aucune divergence. Artefact régional 15463495844, SHA-256 vérifié d1b39d0c63597152e02e113986a52758710cd8e62f1823cb6e8d30e46bbb9185.
- Alpha, Beta, Gamma : 13 nœuds, 18 connexions bidirectionnelles dont deux secrètes, deux objectifs chacun. Alpha/Beta : forêt 7, plaine 3, littoral 3 ; Gamma : plaine 7, forêt 3, littoral 3. Répartition expérimentale, non normative.
- Examen visuel des SVG réels : connexions traversant des nœuds, croisements ambigus, textes traversés, placement fixe et biomes dispersés. Rendu non validé pour le playtest. Corriger le routage et la lisibilité avant clôture régionale ; aucune validation artistique nouvelle.
- Persistance expérimentale mono-écrivain : reçu immuable, journal des objectifs tardifs et fermeture, reprise d'un reçu fermé refusée dans le test. Suppression du journal, concurrence, état complet, Windows et panne réelle non qualifiés ; garanties de production renvoyées à DEV-02. Aucun changement Godot/SaveManager, aucune fusion.

### MAP-LAYOUT-01 — Comparaison expérimentale V1/V2 (1 décembre 2026)

- Workflow 46601187191 réussi, 33/33 tests. Artefact 15463752041, SHA-256 vérifié 200c1736b5041e575565942f3fbd10575ba827e59b5ecd5682edb327f17ad3e3. Six SVG examinés.
- Segments partagés Alpha/Beta/Gamma : 68/45/80 ; points partagés : 130/107/174. Mesures incluant les zones proches des nœuds, non comparables directement à V1.
- V2 orthogonale sur grille par identifiant non retenue comme rendu principal : longs détours, superpositions, lecture dégradée. Conserver les tests de préservation du graphe et de contournement. Priorité proposée : placement topologique et géographique, chemins courts, contrôle des croisements, A* en recours. Aucun changement de règles de gameplay ni validation artistique nouvelle. Prototype régional non clos.

### MAP-LAYOUT-01 — Comparaison V1/V2/V3 (1 décembre 2026)

- Workflow 46603125611 réussi, 34/34 tests, validation régionale réussie. Artefact 15464244235, SHA-256 vérifié b0f558415f56507af922be65b78aabc908365376c76b14702da773988515be6f ; neuf SVG convertis.
- V1/V3 croisements stricts Alpha 3/4, Beta 2/2, Gamma 0/4 ; longueurs en pixels Alpha 4592/3254, Beta 4349/3372, Gamma 4018/2686. Espacement minimal V3 112/104/102 px. V3 réduit la longueur mais augmente les croisements stricts ; ne pas valider le rendu. Mesures ne couvrant pas les contacts colinéaires ni les textes. V2 non retenue comme rendu principal.
- Priorité proposée : conserver V3 comme candidate et appliquer une correction ciblée des croisements, obstacles et textes avec critères mesurables, sans ouvrir une nouvelle famille algorithmique. Qualification à 150 nœuds et continuité des biomes encore non démontrées. Aucun changement de gameplay, Godot ou SaveManager ; aucune fusion.

### MAP-LAYOUT-01 — Clôture du périmètre régional expérimental (1 décembre 2026)

Workflow 46606079508 réussi : 35 tests unitaires et validation régionale. Artefact 15465733297 téléchargé, SHA-256 recalculé 56e85c68ee96a3ccd5550863ae0d292c4ecadb06f7ea442122f2ce2fd7177f94 conforme. Trois SVG convertis et examinés : Alpha/Beta/Gamma espacement minimal 100.59/104.41/100.01 px, zéro passage sur un noeud tiers selon seuil 18 px, croisements stricts 4/2/4, textes lisibles. Retenir V3.1 corrigée pour le prototype logique à 13 noeuds. Clôture limitée à ce périmètre expérimental ; aucun test joueur, rendu artistique, fog of war, persistance de production ni qualification 80/150 noeuds. Les chemins secrets visibles sont réservés au diagnostic. MAP-DUNGEON-01 ouvert : prototype 15 noeuds, génération unique au départ effectif de la Guilde, aucune régénération à l'entrée, contexte régional préservé, sorties réelles, validation V5 et tests de reproductibilité. Aucun changement Godot/SaveManager ni fusion.


### MAP-DUNGEON-01 — Qualification des transitions expérimentales (2 décembre 2026)

- Référence testée : commit 0ad1dfbf9b1e8e9e1e91c3300f9dc3176225f626 ; workflow MAP-GENERATOR-01 https://github.com/Henolos/litd/actions/runs/46696331484 : trois tâches réussies, 40/40 tests unitaires, 300/300 validations de 100 donjons et 300/300 validations de 100 régions, aucune divergence de statut observée dans les résultats individuels.
- Emplacements des outils : `tools/qa/map_generator_01/dungeon.py` (générateur et sorties), `dungeon_cases.py`, `test_dungeon.py`, `test_dungeon_journal.py`, `expedition_journal.py`, `dungeon_preview.py` dans le même répertoire ; workflow `.github/workflows/map-generator-01.yml`. Validateur de référence : `tools/qa/litd_exploration_validator/v1_10/` au commit 42f9b16541dae2046a0824dc0d99629948b7ec6e ; comparateur `tools/qa/map_bench_01/combined.py`.
- Les tests de parcours couvrent les deux variantes de sortie, la reprise de position et découvertes, le refus de sortie invalide, la conservation du reçu immuable et un échec simulé de remplacement du journal. Pas de preuve de résistance à une panne réelle, de concurrence, ni de qualification Godot/Windows.
- Paramètres expérimentaux non canoniques : 15 nœuds, un donjon par région, sortie secondaire facultative vers la tour. La persistance des événements, des récompenses, du temps et des objectifs internes reste à traiter conformément aux règles existantes et à DEV-02 ; aucune modification du SaveManager. Les exports diagnostiques restent à consolider (croisements). PR #670 non fusionnée au moment de cette note historique ; fusion effective le 5 décembre 2026 à 14:31:15 UTC, commit `dc43a1623b9fd82766d5cc1bc17dca75105aabce`.

### Clôture cartographique #670 et réconciliation #693 — 5 décembre 2026

- PR #670 fusionnée : 16 workflows réussis sur `32285c400eb6136be61d4978a0a119e0c75f502c`. Comparaison des 70 chemins communs entre le commit fusionné et `76226ae5662cfabdac7ee0a616c1ee9776f3275b` (#693) : 67 blobs identiques, trois divergences (document maître, `.github/workflows/ci.yml`, `tools/qa/map_bench_01/run.py`). Conservation de main, budget expérimental de 20 000 états et référence diagnostique de 10 000 états ; aucun changement du validateur de production.
- Preuves historiques #693 conservées sur sa branche : contrôleur `tools/qa/reconcile_map_670.py`, workflow `.github/workflows/map-reconcile-check.yml`, commit `792e772b135e9a4e69737116553b7266b4a8cdac`, run 47498955985, job 145608384862 ; résultat historique rapporté MAP_RECONCILE_TECHNICAL_OK 67/67. Qualification rapportée sur `fc9dd54ac125c22e0b2d63acb2e4ca9864da73a1` : 17/17 workflows, 1585 tests Python, CI run 47506790965. Ces résultats ne sont pas une nouvelle qualification de main.
- Classification historique conservée dans #693 : `tools/qa/map_bench_01/reference_outcomes.py`, `tests/python/test_map_reference_outcomes.py`, run 47506790916, job 145632783187 ; deux limitations indéterminées à 10001 états (region_150_c4, dungeon_120_c4). Ces quatre fichiers supplémentaires restent des références historiques sur la révision #693, non transférées dans main. Ne pas remplacer le benchmark corrigé.
- Réserves : recette humaine, persistance métier et compatibilité fonctionnelle BOU restent distinctes de la qualification cartographique. Aucun changement SaveManager ni nouvelle règle. Recherche Internet pertinente obligatoire avant les prochains choix importants. Clôture documentaire conditionnée à la fusion de cette correction et à la vérification de main.


### MAP-DUNGEON-01 — Frontière de persistance et DEV-02 (2 décembre 2026)

Revue des règles BOU-C19/C21/C24, D29, E31, G01–40 (PR #667), TEM-01–20 et du contrat proposé non validé `docs/qa/DEV02_TRANSACTION_CONTRACT.md` (PR #669, ac38930eb83d184af75d2cb20a892141240c4d21). Recherche : https://docs.godotengine.org/en/latest/tutorials/io/saving_games.html ; https://sqlite.org/atomiccommit.html ; https://www.sqlite.org/transactional.html. Ces sources confortent l'identification des états et l'atomicité, sans sélectionner un stockage.

- MAP-DUNGEON-01 : identités stables des lieux et objets à référencer, transitions, rattachement des objectifs, états cartographiques ; aucun nouveau propriétaire des inventaires, récompenses, combats, ressources, horloge ou sauvegardes. Le journal Python demeure un prototype isolé, non un système de production.
- DEV-02 : SaveManager unique, confirmation durable, idempotence, cohérence inter-domaines, récupération, migrations et tests Windows. Contrat et sélection du stockage restent ouverts. Ne pas dupliquer ces travaux dans MAP.
- PER-01 mécanismes : C19/G13/G16 ; PER-02 combats : D29/G09/G12/G37 ; PER-03 récompenses : G11/G14/G19 ; PER-04 ressources : C21/TEM17/G14 ; PER-05 quêtes : C24/G15/G16 ; PER-06 temps : TEM01–20/G15 ; PER-07 reprise : G01–40. Références de chantier provisoires, pas nouvelles règles de jeu. Aucun coefficient temporel, renouvellement, allocation de récompense ou arbitrage de stockage introduit.
- Prochaine action : spécifier les identités et références de lieux nécessaires aux événements internes sans créer de moteur parallèle ; tester leur stabilité et appartenance à la carte, puis transmettre les exigences au contrat DEV-02. Ne rejouer le corpus de graphes que si une modification peut affecter les graphes ou leur validation.


### MAP-DUNGEON-01 — Références persistantes expérimentales (2 décembre 2026)
Outils : `tools/qa/map_generator_01/dungeon_references.py` et `test_dungeon_references.py`, commit a23ff4e61e0f86121fcf0616d56167a58fe6b214. Références versionnées par campagne/région/départ/carte/nœud/catégorie/slot ; aucune mutation du graphe ni propriété d'état gameplay. Les slots sont fournis par les domaines responsables, leur existence métier reste à vérifier ; les identités d'occurrence ne remplacent pas les identités mondiales ou transactionnelles. Transmission DEV-02 : PR #669, `docs/qa/DEV02_MAP_REFERENCE_HANDOFF.md`, commit e984b68eed08eb94e332203d20cfcde6b6518a9d. Tests écrits, résultat CI à contrôler ; représentation définitive non arbitrée.


### MAP-DUNGEON-01 — Clôture du prototype expérimental (2 décembre 2026)

- Workflow https://github.com/Henolos/litd/actions/runs/46831816412 : trois tâches réussies, 42/42 tests unitaires. Références persistantes testées également dans le run 46831332220 (600/600 validations). Placement partagé `tools/qa/map_generator_01/organic_layout.py`, commit e561095474107ef5a41bcebc1c3c4a1f9258a008 ; export `dungeon_preview.py` dans le même répertoire. Archive 15579996691, SHA256 recalculé 5c580ec3fb52d43c8d42442bd1863f1b07d36ff11949a6c2b46f863aa9237c03.
- Alpha/Beta/Gamma : croisements 13/10/7 vers 10/5/3 (-40 % cumulé), espacement minimal 100.13/100.05/100.08 px, zéro proximité de nœud tiers selon seuil et zéro paire proche. Inspection des trois SVG convertis : libellés lisibles, croisements résiduels et espace inutilisé ; passages secrets visibles en diagnostic uniquement. Durée de l'étape d'export des trois cartes environ 4.9 s sur CI, pas un benchmark moteur ni une mesure comparative isolée.
- Clôture limitée au prototype logique et aux exports diagnostiques de 15 nœuds. Aucune recette joueur, DA finale, qualification des grandes cartes, persistance gameplay complète ou intégration Godot. Ces travaux restent distincts ; DEV-02 conserve les garanties de stockage. Pas de fusion. Ne pas poursuivre l'optimisation visuelle avant les retours du playtest.


### MAP-GODOT-01 — Export et raccordement initial (2 décembre 2026)
- Export expérimental : `tools/qa/map_generator_01/export_godot.py` ; workflow `.github/workflows/map-generator-01.yml`, run 46835854904 réussi, artefact 15581699752. Destination générée : `data/prototypes/generated_map_playtest.json` (artefact CI, pas encore ressource versionnée).
- Vue commune : `scripts/prototype/map_graph_view.gd` ; raccordement initial à `scripts/prototype/litd1_node_map_loop.gd`, commit e07e19d804e6a883f166346b9295f0aaa7350d1c. Parcours historique de cinq nœuds affiché ; chargement facultatif du bundle, non exploité pour les déplacements. Connexions explicites dans `data/prototypes/litd1_node_map_loop.json`. Aucun changement SaveManager.
- Compilation et recette Godot non constatées à ce stade ; import effectif du bundle, navigation trois échelles et génération runtime restent à réaliser. Aucun arbitrage de gameplay définitif.


### MAP-GODOT-01 — Recette moteur expérimentale (2 décembre 2026)
Workflow `.github/workflows/map-godot-playtest.yml` ; test `tests/godot/test_map_playtest_headless.gd` ; export préalable via `tools/qa/map_generator_01/export_godot.py`. Tests écrits : chargement, adjacency, refus de téléportation, découverte, entrée/sortie physique et conservation en mémoire. Commit tests bb8a5769785f5be5f0ecdba1e3754747b71e501c. Aucun résultat CI disponible pour 40bc471 lors du contrôle ; compilation et exécution non validées. Zoom réel, sortie alternative, temps, génération native et persistance durable restent à qualifier. Aucun changement SaveManager.


### MAP-GODOT-01 — Navigation trois échelles (2 décembre 2026)
- Recette initiale au commit 7c6a0077 : succès MAP_PLAYTEST_OK communiqué par le responsable du projet ; journaux non contrôlés indépendamment dans cette intervention.
- Vue mondiale consultative ajoutée au contrôleur existant (4cd6f2730e3984a29a1babfa69c42808abe83818), tests de non-mutation de la position et du bundle (0467cd57d7e056836a7a9b2dcf43e49933bf8dfd). Aucun résultat de workflow retourné pour cette dernière révision.
- Contrat de génération runtime à respecter : monde une fois par nouvelle campagne ; cartes locales une fois par départ effectif de la Guilde, ensemble des quêtes acceptées pris en compte ; aucune régénération pour les quêtes découvertes après départ, consultation, zoom, transitions, retour ou rechargement. Le bundle CI fixe ne satisfait pas encore la génération runtime. Réutiliser les générateurs expérimentaux comme référence, sans créer de propriétaire concurrent de la persistance DEV-02.
- Ordre de livraison : recette navigation, génération native et vérification des cycles, intégration artistique selon DA validée, export Windows et playtest. Aucun changement SaveManager ni fusion.


### MAP-GODOT-01 — Validation de la navigation trois échelles (2 décembre 2026)
Run GitHub Actions 46889175919, job smoke 143488299498, commit testé bef1a5dca006a18b76ee874891b61c5fcbae0a36. Journaux directement contrôlés : 19 MAP_PASS, MAP_PLAYTEST_OK, job success ; export Python et import Godot headless réussis. Les quatre contrôles world overview, world cannot travel, world consultation preserves state, world consultation from dungeon sont présents et réussis, ainsi que les quinze contrôles antérieurs. Recette automatisée de navigation sur bundle fixe validée ; clôture de ce sous-périmètre, sans réouverture sauf régression démontrée. Déclenchement push suffisant ; aucune nécessité de workflow_dispatch sur main. Limites : aucune recette visuelle humaine, aucun export Windows, génération runtime et persistance durable non validées. Prochaine priorité : transposition des générateurs en GDScript avec référence Python indépendante et respect des cycles validés. Aucun changement SaveManager ni fusion.


### MAP-GEN-NATIVE-01 — Parité mondiale expérimentale
Port GDScript : `scripts/prototype/map_world_generator.gd` (85aa0878). Référence indépendante : `tools/qa/map_generator_01/world_native_reference.py` ; 25 graines x 4 tailles (3,8,16,32), corpus généré `data/prototypes/world_native_reference.json`. Recette : `tests/godot/test_world_native_headless.gd`, intégrée au workflow existant `.github/workflows/map-godot-playtest.yml` (b608dfb). Comparaison structurelle complète, déterminisme et refus des paramètres invalides ; compilation et résultats non encore confirmés. Ne pas considérer les tailles expérimentales comme des choix définitifs. Aucun changement SaveManager.


### MAP-GEN-NATIVE-01 — Qualification mondiale (2 décembre 2026)
Run 46921022022 (#10), job 143602175204, commit 1eab05e18fc241df7b1131d921aa50f02e5d4aa6 : journaux directement vérifiés, WORLD_NATIVE_OK 100/100 et MAP_PLAYTEST_OK, job success. Parité mondiale expérimentale close pour le corpus défini, sans validation de la persistance ni du cycle campagne runtime. Recherche CI : préciser event=push pour les exécutions push ; le filtre pull_request par défaut ne suffit pas. Prochaine priorité : port régional. Aucun changement SaveManager.


### Registre des outils de développement — ARCH-12 (2026-12-02)

Inventaire technique non normatif, sans validation de gameplay :

- `docs/qa/validate_arch12_traceability.py` — contrôle structurel des 80 règles ; tests `tests/test_arch12_traceability.py`.
- `tools/qa/arch12_spec_validator.py` — inventaire et catégories des 70 scénarios ; tests `tests/python/test_arch12_spec_validator.py`.
- `tools/qa/arch12_reference_model.py` — modèle abstrait des branches causales résolues ; tests `tests/python/test_arch12_reference_model.py`.
- `docs/qa/v110_evidence_assurance.py` — assurance historique V1.10, distincte du runtime ARCH-12.
- Référentiel : `docs/qa/ARCH12_TRACEABILITY_AND_SCENARIOS_2026-11-26.md` et `docs/qa/ARCH12_FUNCTIONAL_TEST_SPEC_2026-11-26.md`.

MC-007 reste ouverte ; aucun des 70 scénarios fonctionnels n'est déclaré exécuté. Les outils ne constituent pas une implémentation du jeu.


## BOU-A — Périmètre et objectifs de la boucle jouable minimale (28 novembre 2026)

**Option C explicitement validée : tranche verticale progressivement extensible.** Accord utilisateur : « Je valide l'option C et les douze règles BOU-A01 à BOU-A12. Enregistre-les dans une nouvelle PR, vérifie les contrôles et passe à BOU-B. »

- BOU-A01 : Réutiliser le prototype existant, sans créer de système parallèle.
- BOU-A02 : Respecter toutes les décisions de conception actives.
- BOU-A03 : Intégrer la Guilde et la préparation des expéditions.
- BOU-A04 : Intégrer une carte régionale interactive à nœuds.
- BOU-A05 : Intégrer une carte interne de donjon interactive à nœuds.
- BOU-A06 : Réutiliser les mécanismes existants de génération hybride après vérification.
- BOU-A07 : Intégrer les combats tactiques 2D au tour par tour.
- BOU-A08 : Utiliser les héros, personnages, créatures et ressources artistiques validés, selon leurs conditions de disponibilité.
- BOU-A09 : Respecter les règles de capture, recrutement, retraite et défaite.
- BOU-A10 : Intégrer l'horloge mondiale et la persistance des conséquences.
- BOU-A11 : Raccorder le système de sauvegarde existant après validation de sa fiabilité.
- BOU-A12 : Valider chaque système séparément, puis leurs interactions et la boucle complète.

ARB-13 : approche validée, périmètre détaillé et critères de succès encore ouverts. Aucun changement moteur, aucune validation runtime. Les réserves MC-007 restent applicables.


## BOU-B — Représentation de la Guilde (28 novembre 2026)

**Option C explicitement validée : Guilde hybride interactive.** Accord utilisateur : « Je valide l'option C et les seize règles BOU-B01 à BOU-B16. Enregistre-les dans la PR #667, vérifie les contrôles GitHub et passe à BOU-C. »

- BOU-B01 : Le refuge constitue le centre opérationnel de la compagnie.
- BOU-B02 : La Guilde constitue le bâtiment central du refuge.
- BOU-B03 : Le refuge dispose d'une représentation générale illustrée et interactive.
- BOU-B04 : Les bâtiments accessibles sont directement sélectionnables.
- BOU-B05 : Les espaces intérieurs peuvent disposer de leurs propres illustrations interactives.
- BOU-B06 : Aucun déplacement libre en 3D n'est nécessaire.
- BOU-B07 : Les personnages présents peuvent être directement sélectionnés pour interagir avec eux.
- BOU-B08 : Les installations disposent d'interfaces contextuelles adaptées à leurs fonctions.
- BOU-B09 : Les tableaux des quêtes et du recrutement sont physiquement voisins dans la Guilde.
- BOU-B10 : La salle des héros permet de consulter et de gérer les réservistes.
- BOU-B11 : Les bâtiments et installations évoluent conformément aux règles de progression déjà validées.
- BOU-B12 : Des événements narratifs peuvent modifier temporairement les interactions disponibles.
- BOU-B13 : Le temps évolue conformément au modèle temporel précédemment validé.
- BOU-B14 : La consultation des interfaces ne constitue pas en elle-même une activité consommant du temps.
- BOU-B15 : Les règles existantes de persistance, de succession, de recrutement et de gestion des captifs restent applicables.
- BOU-B16 : La représentation respecte l'identité sino-gothico-dark fantasy et reste indépendante de la logique fonctionnelle des services.

Validation de conception uniquement ; aucun changement moteur ni test runtime. BOU-C reste à arbitrer. Réserves MC-007 maintenues.


## BOU-C — Cartes régionales et internes des donjons (29 novembre 2026)

**Option C explicitement validée : socle commun et spécialisations.** Accord utilisateur : « Je valide l'option C et les vingt-quatre règles BOU-C01 à BOU-C24. Enregistre-les dans la PR #667, vérifie les contrôles de BOU-B et BOU-C, puis passe à BOU-D. »

- BOU-C01 : Les cartes régionales et internes des donjons sont interactives et structurées en nœuds et connexions.
- BOU-C02 : Elles partagent un socle fonctionnel commun, en réutilisant les mécanismes existants après vérification.
- BOU-C03 : Chaque type de carte conserve ses propriétés et comportements spécifiques.
- BOU-C04 : Les cartes peuvent comporter des embranchements, des boucles et des chemins cachés.
- BOU-C05 : Le joueur peut revenir en arrière lorsque les conditions réelles le permettent.
- BOU-C06 : Les connexions peuvent être conditionnelles ou directionnelles lorsque leur nature le justifie.
- BOU-C07 : La génération respecte l'architecture hybride structurée ARCH-03.
- BOU-C08 : Les identités persistantes des lieux sont distinctes de leur représentation procédurale.
- BOU-C09 : La configuration reste stable pendant une expédition, sauf transformation contextuelle autorisée.
- BOU-C10 : Le brouillard et les connaissances accessibles respectent V7.27.
- BOU-C11 : La connaissance d'un lieu ne révèle pas automatiquement son itinéraire.
- BOU-C12 : Les renseignements géographiques peuvent devenir obsolètes sans effacer les connaissances durables.
- BOU-C13 : La consultation des cartes et la réflexion sur l'itinéraire suspendent le temps.
- BOU-C14 : Les déplacements effectifs consomment du temps conformément à TEM.
- BOU-C15 : Les interactions, récoltes et rencontres appliquent leurs propres règles temporelles.
- BOU-C16 : L'entrée dans un donjon ouvre sa carte interne et conserve le contexte régional nécessaire.
- BOU-C17 : La sortie d'un donjon respecte les accès et conditions réellement disponibles.
- BOU-C18 : La retraite et le retour au refuge respectent RET-NAV et V7.49.
- BOU-C19 : Les transformations des cartes respectent STR, EVT et les conséquences persistantes.
- BOU-C20 : Les ennemis, dépouilles, ressources et objets suivent leurs règles de persistance respectives.
- BOU-C21 : Un aller-retour, un changement de carte ou un rechargement ne provoque aucun renouvellement artificiel.
- BOU-C22 : Les cartes générées respectent le double contrôle de validité V7.38 et son mécanisme de secours.
- BOU-C23 : Un blocage stratégique légitime est distingué d'un défaut de génération ; aucun passage artificiel n'est créé pour le contourner.
- BOU-C24 : Les déplacements, transitions et conséquences confirmées sont sauvegardés conformément à V8.3, sans duplication ni nouveau tirage au rechargement.

Paramètres numériques ouverts. Validation de conception uniquement ; aucun changement moteur ni test runtime. Réserves MC-007 maintenues.


## BOU-D — Intégration des combats tactiques 2D (29 novembre 2026)

**Option C explicitement validée : intégration progressive sur architecture définitive.** Accord utilisateur : « Je valide l'option C, les trente règles BOU-D01 à BOU-D30 et le plan d'intégration en sept phases. Enregistre-les dans la PR #667, vérifie les contrôles de BOU-C et BOU-D, puis passe à BOU-E. »

- BOU-D01 : Réutiliser le système de combat existant après audit.
- BOU-D02 : Ne créer aucun système de combat parallèle.
- BOU-D03 : Les combats sont tactiques, en 2D et au tour par tour.
- BOU-D04 : Une rencontre conserve son identité et son contexte d'origine.
- BOU-D05 : Le déclenchement du combat conserve les états réels des participants.
- BOU-D06 : Les conditions initiales respectent le contexte de la rencontre.
- BOU-D07 : Respecter les règles validées d'initiative, de tours, de rounds et de PA.
- BOU-D08 : Respecter les formations, rangs, tailles et encombrements.
- BOU-D09 : Respecter les règles de mobilité, poussées et collisions.
- BOU-D10 : Respecter les règles de ciblage anatomique.
- BOU-D11 : Respecter les défenses, réactions et interruptions.
- BOU-D12 : Respecter les afflictions, incapacités et règles de mortalité.
- BOU-D13 : Respecter les règles de capture et de changement de contrôle.
- BOU-D14 : Les héros et ennemis utilisent les mêmes mécanismes communs, sous réserve de leurs propriétés spécifiques.
- BOU-D15 : Respecter la direction artistique sino-gothico-dark fantasy.
- BOU-D16 : La représentation 2D présente une impression de profondeur et de relief.
- BOU-D17 : Les personnages disposent de représentations adaptées aux deux orientations de combat.
- BOU-D18 : Un changement de camp conserve l'identité et les propriétés du personnage.
- BOU-D19 : Les équipements interchangeables sont pris en compte dans l'architecture visuelle.
- BOU-D20 : Les portraits et références artistiques validés sont préservés.
- BOU-D21 : Le HUD privilégie la lisibilité et l'accès aux informations tactiques autorisées.
- BOU-D22 : Les animations représentent les résultats du système de combat sans modifier arbitrairement leur résolution logique.
- BOU-D23 : La retraite respecte les règles collectives RET.
- BOU-D24 : La fin du combat respecte intégralement FIN.
- BOU-D25 : Les captifs sont automatiquement transférés au hub uniquement après confirmation de la victoire.
- BOU-D26 : Les blessures, afflictions, morts et autres conséquences persistent selon leurs règles propres.
- BOU-D27 : Les récompenses et crédits respectent la causalité et la possession réelle.
- BOU-D28 : Le temps écoulé respecte TEM et les rounds résolus.
- BOU-D29 : La reprise de l'exploration conserve le contexte et les conséquences de la rencontre.
- BOU-D30 : La sauvegarde des actions et de la résolution finale respecte V8.3, sans duplication ni nouveau tirage.

### Plan d'intégration validé

- D1 — Audit du moteur existant — Identifier les scènes, scripts, ressources et tests réutilisables.
- D2 — Noyau tactique — Initiative, tours, PA, formations et résolution des actions.
- D3 — Mécanismes tactiques avancés — Mobilité, anatomie, défenses, afflictions et collisions.
- D4 — États critiques et changements de contrôle — Mortalité, capture, retraite et persistance.
- D5 — Présentation artistique — Personnages, équipements modulaires, orientations, animations, décors et HUD.
- D6 — Résolution et raccordement — Fin de combat, récompenses, temps, cartes et sauvegarde.
- D7 — Validation technique — Tests automatisés, non-régression et essais sur Windows.

Validation de conception uniquement ; aucune phase exécutée, aucun changement moteur ni test runtime. Réserves MC-007 maintenues.


## BOU-E — Préparation des expéditions, équipements et compagnie (29 novembre 2026)

**Option C explicitement validée : préparation libre avec synthèse et contrôles contextuels.** Accord utilisateur : « Je valide l'option C et les trente-deux règles BOU-E01 à BOU-E32. Enregistre-les dans la PR #667, vérifie les contrôles de BOU-D et BOU-E, puis passe à BOU-F. »

- BOU-E01 : La préparation des expéditions s'effectue depuis le refuge.
- BOU-E02 : Le joueur choisit librement ses quatre combattants actifs parmi les personnages admissibles.
- BOU-E03 : Aucun rôle tactique obligatoire n'est imposé.
- BOU-E04 : Chaque héros conserve son identité unique, sa classe et son histoire.
- BOU-E05 : La disponibilité dépend de l'état réel du personnage et des règles applicables.
- BOU-E06 : Les réservistes ne remplacent pas automatiquement les combattants en expédition.
- BOU-E07 : Les activités des réservistes respectent les règles de progression, de récupération et de temps.
- BOU-E08 : Aucun personnage ne peut être dupliqué entre les différentes interfaces ou compositions.
- BOU-E09 : Les équipements et compétences respectent les permissions de classe.
- BOU-E10 : La personnalisation ne modifie pas l'identité narrative du héros.
- BOU-E11 : L'architecture prend en charge les différentes catégories d'équipement validées.
- BOU-E12 : Chaque équipement possède un détenteur ou un emplacement réel.
- BOU-E13 : Un même équipement ne peut être porté simultanément par plusieurs personnages.
- BOU-E14 : Les équipements conservent leur état physique réel.
- BOU-E15 : Les objets uniques et légendaires respectent leurs règles particulières.
- BOU-E16 : La représentation visuelle des personnages tient compte des équipements portés et de leur orientation.
- BOU-E17 : Réutiliser le système d'inventaire commun après audit.
- BOU-E18 : Respecter les capacités, empilements et contraintes de stockage validés.
- BOU-E19 : Les transferts entre personnages, inventaire et installations préservent les quantités et identités.
- BOU-E20 : Les réparations, améliorations et fabrications respectent les règles de la forge.
- BOU-E21 : Le recyclage reste exclusivement accessible à la forge du refuge.
- BOU-E22 : Les plans de fabrication appris restent acquis selon les règles existantes.
- BOU-E23 : Les opérations consommant des ressources vérifient leur disponibilité réelle.
- BOU-E24 : La consultation des interfaces ne consomme pas de temps par elle-même.
- BOU-E25 : Plusieurs missions compatibles peuvent être poursuivies pendant une même expédition, conformément à ARCH-01.
- BOU-E26 : Les incompatibilités réelles entre missions sont clairement signalées.
- BOU-E27 : Le joueur peut préparer les différentes composantes de son expédition dans l'ordre souhaité.
- BOU-E28 : Une synthèse présente la compagnie, les missions, les équipements et l'état de préparation avant le départ.
- BOU-E29 : Les avertissements tactiques sont distingués des interdictions effectives.
- BOU-E30 : Une composition inhabituelle ou jugée peu efficace ne constitue pas un motif de blocage.
- BOU-E31 : Le départ transmet aux cartes et aux combats les états réels de la compagnie et de ses ressources.
- BOU-E32 : Les opérations confirmées et le départ sont sauvegardés conformément à V8.3, sans duplication ni double consommation.

Paramètres ouverts : capacité des réserves, formations enregistrables, emplacements d'accessoires, permissions détaillées de classe, coûts et durées des activités, disponibilité des blessés, équilibrage de l'inventaire. Validation de conception uniquement ; aucun changement moteur ni test runtime. Réserves MC-007 maintenues.


## BOU-F — Récompenses, progression et conséquences des expéditions (29 novembre 2026)

**Option C explicitement validée : attribution hybride selon la nature des acquis.** Accord utilisateur : « Je valide l'option C et les trente-six règles BOU-F01 à BOU-F36. Enregistre-les dans la PR #667, vérifie les contrôles de BOU-E et BOU-F, puis passe à BOU-G. »

- BOU-F01 : Chaque récompense respecte ses propres conditions d'obtention.
- BOU-F02 : L'accomplissement d'une mission est distinct de la victoire au combat.
- BOU-F03 : Plusieurs missions compatibles peuvent progresser pendant une expédition.
- BOU-F04 : Chaque mission conserve son état de progression propre.
- BOU-F05 : Une récompense déjà attribuée ne peut être obtenue une seconde fois pour le même accomplissement.
- BOU-F06 : L'accomplissement d'une mission ne termine pas automatiquement l'expédition.
- BOU-F07 : Chaque objet conserve une identité ou une quantité traçable selon sa nature.
- BOU-F08 : Le butin respecte les capacités réelles de l'inventaire.
- BOU-F09 : Les biens matériels suivent leur détenteur ou leur emplacement réel.
- BOU-F10 : Les survivants conservent les biens effectivement emportés lors d'une retraite.
- BOU-F11 : Aucun équipement perdu ou abandonné n'est transféré artificiellement à la Guilde.
- BOU-F12 : Les objets perdus, pillés ou abandonnés suivent les règles DEP, RES et PER.
- BOU-F13 : Chaque héros conserve sa progression personnelle selon les règles actives.
- BOU-F14 : Les crédits de maîtrise sont attribués selon les contributions tactiques significatives.
- BOU-F15 : Plusieurs héros peuvent être crédités pour une même situation si leurs contributions le justifient.
- BOU-F16 : Les crédits validés sont conservés après retraite ou échec lorsque le héros survit.
- BOU-F17 : Aucun nouveau crédit personnel n'est attribué après une mort définitive.
- BOU-F18 : Le rattrapage des recrues respecte les exigences de progression personnelle.
- BOU-F19 : Les acquis collectifs restent distincts des acquis personnels.
- BOU-F20 : Les connaissances du bestiaire restent accessibles dans les archives de la Guilde.
- BOU-F21 : Les déblocages collectifs sont transmis conformément aux règles existantes.
- BOU-F22 : Les améliorations permanentes du refuge sont conservées.
- BOU-F23 : La réputation collective reste distincte des relations personnelles.
- BOU-F24 : Les récompenses collectives ne contournent pas les exigences de maîtrise individuelle.
- BOU-F25 : La réussite des objectifs, la survie et les gains sont évalués séparément.
- BOU-F26 : Un échec n'annule pas automatiquement les acquis légitimement obtenus.
- BOU-F27 : Une victoire n'efface pas les blessures, morts ou pertes matérielles.
- BOU-F28 : La retraite conserve les conséquences réellement survenues.
- BOU-F29 : L'anéantissement de la compagnie active déclenche les règles de succession validées.
- BOU-F30 : La succession préserve le monde, les quêtes générales et les acquis collectifs conformément à V8.1–V8.3.
- BOU-F31 : Le retour au refuge présente une synthèse des résultats de l'expédition.
- BOU-F32 : Le bilan distingue les gains, pertes, blessures, morts et objectifs accomplis.
- BOU-F33 : Les conséquences encore inconnues ne sont pas révélées artificiellement au joueur.
- BOU-F34 : Le bilan ne réattribue aucun acquis déjà enregistré.
- BOU-F35 : Les récompenses et conséquences respectent les règles de causalité et de possession.
- BOU-F36 : Les transactions confirmées sont sauvegardées conformément à V8.3, sans duplication ni nouveau tirage.

Validation de conception uniquement ; aucun changement moteur ni test runtime. Réserves MC-007 maintenues. Réconciliation ciblée restante : formulations historiques sur Game Over, maîtrise et biens hors coffre.


## BOU-G — Sauvegarde, reprise et sécurité des états (29 novembre 2026)

**Option C explicitement validée : architecture hybride transactionnelle sécurisée.** Accord utilisateur : « Je valide l'option C, les quarante règles BOU-G01 à BOU-G40 et les seize familles de tests critiques. Enregistre-les dans la PR #667, vérifie les contrôles de BOU-F et BOU-G, puis passe à BOU-H. »

- BOU-G01 : Auditer le gestionnaire de sauvegarde existant avant toute modification.
- BOU-G02 : Ne créer aucun gestionnaire de sauvegarde parallèle.
- BOU-G03 : Respecter l'architecture hybride validée dans V8.3.
- BOU-G04 : Maintenir une sauvegarde active, un secours protégé et un registre transactionnel.
- BOU-G05 : Identifier chaque campagne, transaction et révision de manière non ambiguë.
- BOU-G06 : Enregistrer les modifications d'état dans des transactions cohérentes.
- BOU-G07 : Une transaction incomplète ne peut être présentée comme confirmée.
- BOU-G08 : La confirmation durable précède les actions dépendant d'une conséquence irréversible.
- BOU-G09 : Les morts définitives font l'objet d'une journalisation durable prioritaire.
- BOU-G10 : Les transitions de succession font l'objet d'une journalisation durable prioritaire.
- BOU-G11 : Les crédits et récompenses confirmés ne sont attribués qu'une seule fois.
- BOU-G12 : Les résultats aléatoires déjà confirmés sont conservés.
- BOU-G13 : Les effets différés conservent leurs données de résolution et leur causalité.
- BOU-G14 : Les objets, équipements et ressources conservent leur possession réelle.
- BOU-G15 : Les déplacements, transitions de carte et modifications temporelles restent cohérents.
- BOU-G16 : La sauvegarde couvre les états persistants de l'ensemble de la boucle jouable.
- BOU-G17 : La reconstruction applique les transactions confirmées dans leur ordre valide.
- BOU-G18 : La reconstruction ne rejoue pas les actions déjà résolues.
- BOU-G19 : La réapplication d'une transaction confirmée est idempotente.
- BOU-G20 : Les invariants fonctionnels sont contrôlés avant autorisation de reprise.
- BOU-G21 : Une empreinte canonique permet de comparer les états persistants équivalents.
- BOU-G22 : La représentation canonique est déterministe et versionnée.
- BOU-G23 : Les empreintes d'intégrité ne remplacent pas les contrôles fonctionnels.
- BOU-G24 : Une divergence non expliquée interdit la validation automatique de l'état restauré.
- BOU-G25 : Chaque sauvegarde identifie sa version de format.
- BOU-G26 : Les migrations sont explicites, contrôlées et testées.
- BOU-G27 : Une migration préserve les conséquences permanentes et les identités.
- BOU-G28 : Une migration échouée ne détruit pas la source de récupération.
- BOU-G29 : Le secours technique ne constitue pas un mécanisme de retour arrière libre.
- BOU-G30 : Une restauration ne peut annuler une conséquence irréversible confirmée.
- BOU-G31 : Une récupération non démontrable entraîne un refus sécurisé.
- BOU-G32 : Les erreurs de sauvegarde et de récupération sont signalées sans masquer leur gravité.
- BOU-G33 : Tester les interruptions aux différentes frontières transactionnelles.
- BOU-G34 : Tester les écritures incomplètes, les corruptions et les incohérences de révision.
- BOU-G35 : Tester les tentatives de réapplication et de duplication des transactions.
- BOU-G36 : Tester la conservation des morts, captures, récompenses et successions.
- BOU-G37 : Tester la reprise des combats sans nouveau tirage des résultats confirmés.
- BOU-G38 : Tester les migrations et la récupération depuis le secours technique.
- BOU-G39 : Vérifier les garanties réelles de persistance sur la plateforme Windows ciblée.
- BOU-G40 : Interdire la validation technique du système tant que les critères critiques de recette ne sont pas satisfaits.

### Seize familles de tests critiques validées

- G-T01 : Interruption avant écriture — Dernier état cohérent conservé. Non exécuté.
- G-T02 : Interruption pendant écriture — Transaction incomplète non confirmée. Non exécuté.
- G-T03 : Interruption après confirmation — Conséquence durable préservée. Non exécuté.
- G-T04 : Sauvegarde active corrompue — Récupération cohérente ou refus. Non exécuté.
- G-T05 : Journal corrompu — Détection et récupération contrôlée. Non exécuté.
- G-T06 : Transaction appliquée deux fois — Aucune duplication. Non exécuté.
- G-T07 : Mort définitive — Aucune résurrection. Non exécuté.
- G-T08 : Succession — Aucun successeur dupliqué. Non exécuté.
- G-T09 : Reprise de combat — Aucun nouveau tirage confirmé. Non exécuté.
- G-T10 : Inventaire — Aucune création ou perte injustifiée. Non exécuté.
- G-T11 : Migration de format — Conséquences conservées. Non exécuté.
- G-T12 : Échec de migration — Source de récupération préservée. Non exécuté.
- G-T13 : Déplacement entre cartes — Position et temps cohérents. Non exécuté.
- G-T14 : Échec de reconstruction — Reprise refusée. Non exécuté.
- G-T15 : Écriture Windows interrompue — Garanties de durabilité vérifiées. Non exécuté.
- G-T16 : Comparaison des états — Invariants et empreintes conformes. Non exécuté.

Paramètres ouverts : sérialisation, algorithme d'empreinte, granularité, fréquence des instantanés, synchronisation durable Windows, compactage, performances et politique de migration. Arbitrages 37 à 40 à consolider en détail ; les principes explicitement validés ci-dessus s'appliquent. Validation de conception uniquement ; aucun changement moteur ni test runtime. Réserves MC-007 maintenues.


## BOU-H — Interfaces et continuité de la boucle jouable (29 novembre 2026)

**Option C explicitement validée : interface commune avec adaptation contextuelle.** Accord utilisateur : « Je valide l'option C, les trente-six règles BOU-H01 à BOU-H36 et les dix familles de tests ergonomiques. Enregistre-les dans la PR #667, consolide les contrôles de BOU-F, BOU-G et BOU-H, puis passe à BOU-I. »

- BOU-H01 : Auditer les interfaces et scènes existantes avant modification.
- BOU-H02 : Réutiliser les composants communs compatibles.
- BOU-H03 : Ne créer aucun système de navigation parallèle inutile.
- BOU-H04 : Adapter les interfaces au contexte réel du jeu.
- BOU-H05 : Respecter la direction artistique sino-gothico-dark fantasy.
- BOU-H06 : Privilégier la visibilité du jeu et la lisibilité des informations.
- BOU-H07 : Conserver une barre de navigation horizontale compacte.
- BOU-H08 : Utiliser un menu principal commun avec des accès contextuels.
- BOU-H09 : Afficher les informations détaillées à la demande.
- BOU-H10 : Mémoriser le dernier sous-menu consulté.
- BOU-H11 : Conserver les filtres compatibles lors du changement de héros.
- BOU-H12 : Actualiser immédiatement les informations propres au personnage sélectionné.
- BOU-H13 : Les informations collectives restent indépendantes du héros sélectionné.
- BOU-H14 : Les menus consultatifs respectent les règles temporelles récentes TEM.
- BOU-H15 : Présenter le héros en entier dans sa fiche d'équipement.
- BOU-H16 : Représenter les équipements, blessures, amputations et prothèses selon l'état réel du héros.
- BOU-H17 : Le survol anatomique présente les informations rapides connues.
- BOU-H18 : L'inspection approfondie permet d'accéder aux détails de la zone sélectionnée.
- BOU-H19 : Les états et effets disposent d'une présentation unifiée et filtrable.
- BOU-H20 : Les caractéristiques affichent leur valeur effective et leurs détails à la demande.
- BOU-H21 : Le HUD de combat reste compact et contextuel.
- BOU-H22 : Les informations tactiques essentielles restent visibles sans inspection supplémentaire.
- BOU-H23 : L'ordre d'initiative respecte les règles INIT.
- BOU-H24 : La sélection d'une compétence met en évidence les cibles et zones anatomiques accessibles.
- BOU-H25 : Les probabilités et conséquences connues sont consultables avant l'action.
- BOU-H26 : Le clic gauche sur une cible valide exécute la compétence offensive sélectionnée.
- BOU-H27 : L'inspection contextuelle ne déclenche aucune attaque ni consommation de PA.
- BOU-H28 : Échap permet d'annuler le ciblage non confirmé.
- BOU-H29 : Les intentions ennemies sont révélées uniquement selon les connaissances et signaux autorisés.
- BOU-H30 : Les secrets, passifs inconnus et informations non découvertes restent masqués.
- BOU-H31 : Les transitions entre interfaces préservent les états réels du jeu.
- BOU-H32 : Un changement d'écran ne déclenche aucune modification injustifiée des données.
- BOU-H33 : Les actions confirmées respectent les transactions BOU-G et V8.3.
- BOU-H34 : Les erreurs critiques et problèmes de sauvegarde sont clairement signalés.
- BOU-H35 : Les commandes, tailles de texte et contrastes doivent être vérifiés sur les configurations ciblées.
- BOU-H36 : La validation des interfaces nécessite des essais réels de navigation, de lisibilité et de non-régression.

### Dix familles de tests ergonomiques validées

- H-T01 : Navigation entre la Guilde et les cartes. Non exécuté.
- H-T02 : Changement de héros et actualisation des données. Non exécuté.
- H-T03 : Équipements et représentation anatomique. Non exécuté.
- H-T04 : Lisibilité du HUD. Non exécuté.
- H-T05 : Ciblage anatomique et annulation. Non exécuté.
- H-T06 : Inspection sans consommation de PA. Non exécuté.
- H-T07 : Respect du brouillard et des connaissances. Non exécuté.
- H-T08 : Transitions sans modification des états. Non exécuté.
- H-T09 : Affichage des erreurs de sauvegarde. Non exécuté.
- H-T10 : Résolutions d'écran et accessibilité. Non exécuté.

Paramètres ouverts : dimensions HUD, polices, animations, raccourcis et confirmations exceptionnelles. Réconciliation restante : ancienne évolution du monde pendant les menus versus TEM récent. Validation de conception uniquement ; aucun changement moteur ni test runtime. Réserves MC-007 maintenues.


## BOU-I — Critères de recette et tests d'intégration (29 novembre 2026)

**Option C explicitement validée : validation hybride multicouche.** Accord utilisateur : « Je valide l'option C, les quarante règles BOU-I01 à BOU-I40, les vingt-quatre scénarios de recette et les critères de validation. Enregistre-les dans la PR #667, vérifie les contrôles de BOU-H et BOU-I, puis lance BOU-J. »

- BOU-I01 : Auditer les tests existants avant d'en créer de nouveaux.
- BOU-I02 : Réutiliser les infrastructures de test compatibles.
- BOU-I03 : Associer les exigences critiques à des preuves vérifiables.
- BOU-I04 : Définir les résultats attendus avant l'exécution des tests.
- BOU-I05 : Identifier précisément la version du code et des ressources testées.
- BOU-I06 : Utiliser des données de test isolées des sauvegardes réelles.
- BOU-I07 : Distinguer les tests réussis, échoués, ignorés, annulés et non exécutés.
- BOU-I08 : Ne jamais présenter une absence d'erreur détectée comme une garantie absolue.
- BOU-I09 : Tester les règles élémentaires indépendamment des interfaces.
- BOU-I10 : Tester les comportements nominaux et les cas limites.
- BOU-I11 : Vérifier les invariants de chaque système.
- BOU-I12 : Tester les interactions entre les différents systèmes.
- BOU-I13 : Vérifier les conséquences différées et les chaînes causales.
- BOU-I14 : Utiliser des scénarios reproductibles avec des données maîtrisées.
- BOU-I15 : Tester également plusieurs configurations et graines de génération.
- BOU-I16 : Ajouter des tests de non-régression pour les anomalies corrigées.
- BOU-I17 : Vérifier le parcours complet depuis la Guilde jusqu'au retour d'expédition.
- BOU-I18 : Vérifier les cartes régionales et internes à nœuds.
- BOU-I19 : Vérifier la continuité des états entre exploration et combat.
- BOU-I20 : Vérifier les mécanismes de combat tactique applicables.
- BOU-I21 : Vérifier les scénarios de victoire, d'échec et de retraite.
- BOU-I22 : Vérifier les captures, morts définitives et successions.
- BOU-I23 : Vérifier la progression, les récompenses et la possession des biens.
- BOU-I24 : Vérifier la persistance du monde entre plusieurs expéditions.
- BOU-I25 : Exécuter les seize familles de tests critiques BOU-G.
- BOU-I26 : Injecter des interruptions aux frontières transactionnelles pertinentes.
- BOU-I27 : Vérifier la récupération sans duplication ni nouveau tirage confirmé.
- BOU-I28 : Vérifier l'intégrité des conséquences irréversibles.
- BOU-I29 : Vérifier le refus sécurisé des restaurations incohérentes.
- BOU-I30 : Tester la fermeture et la reprise sur la plateforme Windows ciblée.
- BOU-I31 : Exécuter les dix familles de tests ergonomiques BOU-H.
- BOU-I32 : Vérifier l'utilisation effective des ressources artistiques validées.
- BOU-I33 : Vérifier les orientations, équipements et états visuels des personnages.
- BOU-I34 : Vérifier la lisibilité du HUD et l'absence de chevauchements bloquants.
- BOU-I35 : Préserver les originaux artistiques et contrôler leur intégrité.
- BOU-I36 : Conserver les rapports, journaux et preuves d'exécution pertinents.
- BOU-I37 : Classer les anomalies selon leur gravité et leur caractère bloquant.
- BOU-I38 : Appliquer la règle permanente d'audit borné sans affaiblir les garanties critiques.
- BOU-I39 : Appliquer les exigences MC-007 avec des preuves techniques complémentaires et examinables.
- BOU-I40 : Interdire la validation de la boucle jouable tant que ses critères critiques de recette ne sont pas satisfaits.

### Vingt-quatre scénarios de recette validés

- I-T01 : Navigation dans le refuge. Non exécuté.
- I-T02 : Recrutement et réservistes. Non exécuté.
- I-T03 : Composition et équipements. Non exécuté.
- I-T04 : Missions compatibles. Non exécuté.
- I-T05 : Carte régionale. Non exécuté.
- I-T06 : Carte interne du donjon. Non exécuté.
- I-T07 : Génération, chemins et accessibilité. Non exécuté.
- I-T08 : Temps, événements et persistance. Non exécuté.
- I-T09 : Initiative, tours et PA. Non exécuté.
- I-T10 : Formations, mobilité et anatomie. Non exécuté.
- I-T11 : Défenses, afflictions et réactions. Non exécuté.
- I-T12 : Capture et changement de contrôle. Non exécuté.
- I-T13 : Victoire et résolution finale. Non exécuté.
- I-T14 : Retraite et abandon. Non exécuté.
- I-T15 : Mort définitive et succession. Non exécuté.
- I-T16 : Récompenses, maîtrise et inventaire. Non exécuté.
- I-T17 : Retour à la Guilde. Non exécuté.
- I-T18 : Nouvelle expédition et persistance. Non exécuté.
- I-T19 : Interruption et récupération. Non exécuté.
- I-T20 : Intégrité et absence de duplication. Non exécuté.
- I-T21 : Ergonomie et HUD. Non exécuté.
- I-T22 : Intégrité et rendu des ressources artistiques. Non exécuté.
- I-T23 : Exécution sur Windows. Non exécuté.
- I-T24 : Boucle jouable complète. Non exécuté.

### Critères obligatoires de validation

- Tous les scénarios critiques applicables exécutés et réussis.
- Aucune anomalie critique ou majeure non résolue.
- Seize familles de tests de sauvegarde validées.
- Dix familles de tests ergonomiques validées.
- Aucune duplication ou résurrection injustifiée.
- Ressources artistiques validées effectivement utilisées.
- Boucle complète exécutée sur Windows.
- Preuves techniques conservées et examinables.
- Réserves non bloquantes identifiées et documentées.

Validation de conception uniquement ; aucun changement moteur ni exécution de ces scénarios. Réserves MC-007 maintenues.


## BOU-J — Réconciliation documentaire, cycles 1 et 2 (29 novembre 2026)

- EC01 : V8.1 n°4/6 et BOU-F29/30 prévalent sur la fin définitive de campagne ; mort définitive des engagés, succession et réservistes conservés.
- EC02 : V8.2 n°14–19 et BOU-F14/24 prévalent sur les déblocages par niveau seul ; maîtrise personnelle, autres conditions inchangées.
- EC03 : V8.1 règles actives 4/6, DEP-10/11/13/15/20, PER-06/07 et BOU-F09/11/12 prévalent sur la disparition générale des biens hors coffre pour les catégories explicitement couvertes. Coffre et équipements des réservistes conservés ; biens abandonnés et équipements des morts suivent leur possession et devenir réel. Sort précis des autres catégories hors coffre non explicitement couvertes (notamment or et ressources du sac commun après anéantissement) : réserve à arbitrer, aucune suppression ni transfert automatique déduit.
- EC04 : TEM-02 du 28 novembre et BOU-C13/E24/H14 prévalent sur le temps continu pendant les menus consultatifs.

Contrôle de présence : 266 identifiants BOU-A à I, sans doublon ni manque. Les règles BOU restent textuellement inchangées. Les formulations historiques sont conservées et annotées. Fidélité A–D aux propositions originales à corroborer par sources conversationnelles complètes ; ne pas assimiler la présence à une preuve exhaustive de fidélité. BOU-I : sept workflows réussis sur 62f46b01f433b49abb1e67ea017de68e830eb17c. Réserves MC-007 et recette moteur/Windows maintenues. Cycle 2 partiel : contrôles du nouveau commit et réserve EC03 à traiter avant clôture.


### BOU-J — EC03 : arbitrage complémentaire validé le 29 novembre 2026

Accord explicite : « Je valide EC03 : l'or transporté et les ressources du sac commun restent sur le lieu de la défaite et suivent les règles de possession, de pillage, de persistance et de récupération. Enregistre cette décision, termine la vérification des 82 règles restantes, clôture le cycle 2 et lance le cycle 3 de BOU-J. »

Cette décision lève la réserve EC03 relative à l'or transporté et aux ressources du sac commun. Elle prévaut sur la disparition automatique historique hors coffre. Les biens du coffre et les équipements des réservistes restent conservés ; DEP, RES, PER, BOU-F09/11/12 et V8.3 restent applicables. Aucun transfert automatique ni récupération garantie.

Cycle 3 ouvert pour contrôle final : fidélité textuelle A–D encore à corroborer sur les propositions originales complètes (validation explicite retrouvée, texte intégral non restitué), CI finale et MC-007 à consolider. Cycle 2 : corrections enregistrées, clôture de vérification conditionnée aux preuves restantes. Aucun test runtime nouveau.


### BOU-J — Décision de principe MC-007 et registre de transfert (29 novembre 2026)

Accord utilisateur : « Je valide le principe de clôture documentaire avec réserves MC-007. Termine les vérifications J02, J03, J05, J07 et J08, enregistre les réserves techniques, actualise la PR #667 et fusionne-la uniquement si toutes les conditions documentaires et protections obligatoires sont satisfaites. Puis passe au développement effectif de la boucle jouable. »

- RES-BOU-01 : audit du gestionnaire de sauvegarde existant.
- RES-BOU-02 : seize familles de tests critiques de sauvegarde.
- RES-BOU-03 : dix familles de tests ergonomiques.
- RES-BOU-04 : vingt-quatre scénarios de recette transversaux.
- RES-BOU-05 : intégrité et utilisation effective des ressources artistiques.
- RES-BOU-06 : recette complète sous Windows.
- RES-BOU-07 : consolidation des garanties techniques MC-007 ; aucune IV&V formelle revendiquée.

Preuves : 82 règles A–D identiques aux versions historiques 4d90ffda1d79a04fa51b01b27df43a2ed86d8046 (A/B), ed3b046d04c99d59f0f38bbe201342cc3fa3e5d0 (C), 91f85611e8175b58590b0eb5a2676080273d1ed8 (D). Réserve J02 : texte conversationnel intégral non accessible, transcription initiale non certifiée. J03 : quatre contradictions connues réconciliées, cohérence exhaustive non démontrée. J05 : paramètres ouverts E (réserve, formations, accessoires, classes, activités, blessés, inventaire), G (sérialisation, empreintes, granularité, instantanés, durabilité Windows, compactage, performances, migration, détail G37–40), H (HUD, polices, animations, raccourcis, confirmations) restent ouverts ; aucun arbitrage implicite. J07 : 7/7 workflows réussis sur 6aac7703fc7ac34567a30050b3bb3ef148580f36 ; CI 46252390760, quality-full volontairement exclu des événements pull_request et merge_group par ci.yml, non exécuté. J08 : MC-004 exige pondération préalable ; avancement réel à évaluer, ratio historique 4/12 distinct. MC-007 et MC-008 interdisent la validation critique et la clôture si garanties obligatoires manquantes. La validation de principe ne vaut pas dérogation aux preuves documentaires manquantes. Fusion non autorisée tant que ces conditions restent ouvertes. Aucun changement moteur.


### BOU-J — Registre de traçabilité individuelle (2 décembre 2026)

Matrice : `docs/qa/BOU_J_RULE_TRACEABILITY_2026-12-02.md`. Les 266 textes sont identiques à #667 ; les références complémentaires et quatre écarts potentiels restent à qualifier individuellement. Aucun changement de règle, aucune validation runtime. J02/J03/J05/J07/J08 et MC-007 restent ouverts.


### BOU-J — Réconciliation ciblée AUD-BOU-01–06 (2 décembre 2026)

La matrice `docs/qa/BOU_J_RULE_TRACEABILITY_2026-12-02.md` couvre 266/266 règles : 75 preuves partielles, 191 sans preuve suffisante. Les textes normatifs BOU restent inchangés.

- AUD-BOU-01 : décision du 30 novembre, #670 MAP-PT-001 : carte mondiale générée à la nouvelle partie ; cartes régionales et donjons concernés générés une seule fois au départ effectif de la Guilde, même avec plusieurs missions. Acceptation, mission tardive, entrée en donjon et chargement ne régénèrent pas. Transformations autorisées distinctes de la génération. Référence #670 encore en branche ; intégration et qualification non attestées.
- AUD-BOU-02 : corpus AFF/EL/AEL/REB/COM-RES/CTRL ([maître de référence](https://github.com/Henolos/litd/blob/b89a5f13920e54144293ccd21a029dd7ef2d84dd/docs/conception/LITD1_DOCUMENT_MAITRE.md#L5680-L5854) ; erratum : le renvoi historique #673 de la matrice conservée ne désigne pas ce corpus) : immunités absolues dans leur périmètre, pas de transformation partielle ni changement d'état ajouté, trois rebonds électriques maximum après impact initial, symétrie et causalité conservées. Choix numérique CTRL et simulations restent ouverts ; aucune adoption supplémentaire.
- AUD-BOU-03 : V8.2 et ARCH-12 distinguent crédit personnel de maîtrise, contributions causales et statut Némésis. Plusieurs crédits justifiés possibles ; zéro ou un responsable principal selon preuve ; aucun statut Némésis automatique par crédit. Aucun crédit de maîtrise posthume ; archives causales distinctes. Seuils indicatifs non équilibrés.
- AUD-BOU-04 : BOU-G et V8.3, contrat `docs/reconstruction/SAVE_CONTRACT_RECONCILIATION_20261201.md` (#677) : gestionnaire unique, aucune intégration avant qualification DEV-02 (#669/#678). Départ, résolution, possession, mort et succession doivent respecter les frontières transactionnelles. Aucun choix de stockage ni garantie de durabilité physique déduit des laboratoires.
- AUD-BOU-05 : les dispositions historiques de `docs/BIBLE_UX_UI_LITD.md` §10.1 (hub physique), §3.4 (clic inspection) et §6 (liste équipement) sont à lire sous préséance BOU-B03–06, H26–28 et catégories validées : refuge illustré interactif, clic gauche offensif en ciblage valide, inspection distincte sans PA, annulation Échap ; arme et catégories validées armure, casque, gants, jambières, bottes, collier, bagues. Aucun nouveau raccourci fixé. TEM-02 prévaut pour menus consultatifs.
- AUD-BOU-06 : ADR `docs/knowledge/decisions/ADR-20261130-compagnie-prologue.md` : compagnie narrative du prologue, Mara/Wei/Sami (noms provisoires) et personnage créé par le joueur ; composition libre ultérieure selon V5.4/BOU-E, sans rôle obligatoire ni remplacement automatique. Aucune assignation technique arbitraire.

Réserves transférées : RES-BOU-01/02 vers DEV-02 ; RES-BOU-03 vers interfaces ; RES-BOU-04 vers intégration BOU ; RES-BOU-05 vers art/équipement ; RES-BOU-06 vers recette Windows ; RES-BOU-07 transversal MC-007. Responsabilités proposées par chantier, sans validation technique. J05 : paramètres ouverts déjà recensés restent ouverts, dont CTRL ; aucune valeur nouvelle. J02 provenance conversationnelle incomplète ; J03 six écarts traités par préséance documentaire, cohérence exhaustive non revendiquée ; J07 CI du commit final à vérifier ; J08 pondération et conditions MC-004/007/008 non levées. Clôture documentaire conditionnelle seulement ; aucune fusion autorisée à ce stade. Ne pas répéter la revue des 266 lignes sans élément nouveau.



### BOU-J — Actualisation des références au 6 décembre 2026

Les mentions historiques ci-dessus restent datées. #670 fusionnée (`dc43a1623b9fd82766d5cc1bc17dca75105aabce`), réconciliation documentaire #696 fusionnée (`c9d2200488334e4e19d79cd9cd133a42d1fe3ac8`), #693 close sans fusion. SQLite choisi par validation utilisateur du 3 décembre, qualification DEV-03 #685 en cours ; aucune intégration SaveManager présumée. J07 : neuf workflows réussis sur #694 `04bd0a3c965ad60510a97dcaee35b68c55dc92ba`, nouvelle CI requise. J02, J08 et MC-007 restent ouverts ; aucune promotion des preuves ni modification des 266 règles. Recherche Internet pertinente avant tout prochain choix important.

### Registre des outils de développement — banc équipements 2D (#668)

- Scène isolée : `scenes/tests/combatant_equipment_rig_preview.tscn` ; lancement `godot --path . res://scenes/tests/combatant_equipment_rig_preview.tscn`.
- Script : `scripts/tests/combatant_equipment_rig_preview.gd` ; Skeleton2D/Bone2D et ancres tête/main.
- Candidats non canoniques et empreintes : `art/candidates/litd1_equipment_rig/equipment_manifest.json` et quatre PNG associés.
- Contrôle : `.github/workflows/equipment-rig-integrity.yml` (commit ce751639023cde19510209f093047b60999a2030), résultats à vérifier.
- Révision du banc initial : c6e70620717030c83413516c0b7e77e77793055b. Mannequins géométriques, pas de clips animés, arme de Seth non définie ; aucun équipement canonique ni scène de production modifiés. Contrôle graphique historique rapporté dans #668, non reproduit ici. Ne pas assimiler ce banc à un rig générique par physionomie.

- Recherche appliquée : [rig 2D modulaire](../research/LITD1_RIG_2D_MODULAIRE.md), expérimental ; essai visuel proposé, non exécuté.

## Registre des outils de développement — GAMEPLAY-LAB-01

- Dépôt : Henolos/litd ; branche dev/gameplay-lab-01 ; PR #682 (brouillon, non fusionnée).
- Référence technique vérifiée : commit `8d3ded50c1ce783b58fc72e45d956e47bdbb1d64`.
- Emplacement : `gameplay_lab/` ; orchestrateur `gameplay_lab/campaign.py` ; simulateurs et résultats historiques `gameplay_lab/legacy/` ; manifeste `gameplay_lab/manifest04.json` ; tests `gameplay_lab/test_campaign.py` et `gameplay_lab/test_security.py` ; preuve historique `gameplay_lab/tests.log`.
- Fonction : laboratoire expérimental transversal, conservation des simulateurs de combat V2 à V18, exécution isolée par répertoire et reprise au niveau du scénario. Aucun raccordement au moteur Godot.
- Exécution locale Linux : `cd gameplay_lab && python -m unittest discover -v` ; dépendances observées Python 3.13.5, jsonschema 4.26.0, NumPy 2.3.5, SciPy 1.17.0 (pas de verrouillage exhaustif ni audit de vulnérabilités validé).
- Contrôles : 17/17 SHA-256 originaux conformes au manifeste ; 25/25 blobs techniques conformes à l'archive 08 ; nouvelle recette locale 19/19 en 18,465 s. Échec historique V11 conservé. Pas de recette GitHub Actions.
- Réserves : Linux/fcntl, absence de confinement système, schémas historiques incomplets, audit des dépendances et revue indépendante restant à effectuer. Ne pas activer de CI sensible ni fusionner avant décision et contrôles requis. Mettre à jour ce registre lors de tout déplacement.

### GAMEPLAY-LAB-01 — Interface du registre (2026-12-02)
- `gameplay_lab/registry_adapter.py` (blob `6c2781fcabb297a52496678da93292df8bdf3879`) et `gameplay_lab/test_registry_adapter.py` (blob `17d0bb7fe0b7e6bbc49222b54c48f25d52862ee0`), commit `d6dc2bac823579ac67f7faa86b3213ecf424f019`, PR #682.
- Interface de sélection par maturité, activation explicite, contrôle des dépendances, chemins, délais et schémas ; registre `gameplay_lab/registry/modules.json` ; recherche `gameplay_lab/registry/research.md`.
- Recette locale sur copies conformes aux blobs Git : `python -m unittest discover -v`, 28/28 en 17,928 s ; test complémentaire réel sur scénario synthétique isolé : completed puis reused. Aucun scénario historique activé, aucune CI exécutée. Plafond provisoire de 3600 secondes par scénario, non validé définitivement. Réserves de sécurité antérieures maintenues.

### GAMEPLAY-LAB-01 — Réconciliation et sécurisation CI (2026-12-02)

- Réconciliation effectuée sur une branche de travail dérivée de `dev/gameplay-lab-01`, sans mise à jour de `main` : base `main` `be07b1fa26fbac68c0d7cbc2df8fdc851b9d7cb7`, tête source de la PR #682 `98ef6f78240f054b23c006806132672abd570537`, ancêtre commun `cdb3a5a8bde4e55c9af0ffecd1759d26a235c718`. PR #682 reste ouverte et non fusionnée.
- Le seul conflit était ce document maître ; les deux entrées de GAMEPLAY-LAB-01 et du banc équipements 2D (#668) sont conservées ensemble. Les 8 fichiers de #668 ont été comparés par identifiants de blobs Git et correspondent exactement à `main`. Les 30 fichiers préexistants sous `gameplay_lab/` correspondent exactement à la branche source. `.github/workflows/lab-check.yml` est modifié intentionnellement pour ajouter les contrôles ci-dessous.
- Dépendances d’exécution inventoriées depuis les imports : `jsonschema==4.26.0`, `numpy==2.5.5` et `scipy==1.18.1`. Sources directes : `gameplay_lab/requirements.in`; versions transitives et empreintes SHA-256 : `gameplay_lab/requirements.lock`. Installation prévue et reproductible avec `python -m pip install --require-hashes -r gameplay_lab/requirements.lock`.
- Vérification locale isolée : `pip-audit==2.10.1 --require-hashes -r gameplay_lab/requirements.lock` a rendu `No known vulnerabilities found`. Cette conclusion porte sur les avis connus dans la source PyPI au moment du contrôle ; elle ne prouve pas l'absence de vulnérabilité inconnue ni l'intégrité de tous les outils de la chaîne.
- Vérification locale des copies de travail : marqueur `LAB_INTEGRITY_OK`, 17/17 empreintes historiques, syntaxe Python analysée ; `LAB_UNITTESTS_OK 28/28`, 28 tests réussis en 1,324 s sous Python 3.12. Les scénarios historiques n'ont pas été exécutés.
- `LAB-CHECK` est configuré pour auditer les dépendances épinglées, installer le lock avec hachages, vérifier les sources historiques et exécuter exactement 28 tests. Checkout, setup-python et l'action PyPA pip-audit sont épinglés par SHA ; permissions `contents: read`, persistance des identifiants checkout désactivée. La réconciliation a été publiée sur la branche de la PR par le commit GitHub `4c0b3a71d0676d69d540aebf27767a61f9b5ea54` (parents : tête source `98ef6f78240f054b23c006806132672abd570537` et `main` `be07b1fa26fbac68c0d7cbc2df8fdc851b9d7cb7`). La PR est fusionnable (`mergeable: true`), ouverte et non fusionnée. À la vérification du 2 décembre, aucun run LAB-CHECK associé au commit n’était retourné pour les événements `pull_request` ou `push` ; aucun journal distant ne permet donc encore d’attester `LAB_INTEGRITY_OK`. La vérification après l’actualisation ne fait apparaître aucun run : l’interface Actions indique explicitement « This workflow does not exist » et l’API du dépôt renvoie 404 pour `.github/workflows/lab-check.yml` sur `main`. La définition existe uniquement sur la branche de la PR. GitHub exige la présence du fichier sur la branche par défaut pour `workflow_dispatch`; aucun bouton de lancement manuel n’est donc disponible. Le run `pull_request` n’a pas été créé malgré une PR fusionnable et ses chemins modifiés. En conséquence, `LAB_INTEGRITY_OK` n’est pas attesté dans des journaux GitHub. La PR séparée #683 (`ci/enable-lab-check-default-branch-20261202` → `main`) a été créée en brouillon au commit de branche `80c5fe4b1df2b1666248ffebc1103cc2df8a620a`; elle ajoute uniquement `.github/workflows/lab-check.yml`, sans code de laboratoire ni gameplay. Son filtre `pull_request` cible `gameplay_lab/**` pour ne pas exécuter le laboratoire absent de cette PR d’amorçage. Elle n’est pas fusionnée : le déclenchement manuel et la vérification des journaux de #682 restent en attente de sa revue et de sa fusion. La PR #682 reste ouverte et non fusionnée.
- Aucun fichier de règle ou d'implémentation de gameplay n'a été modifié. Réserves maintenues : exécution Linux seulement (`fcntl`), aucune sandbox système dédiée ; le job CI exécute les tests de la PR et ne reçoit qu'un jeton GitHub en lecture. Les résultats locaux ne sont pas un résultat GitHub CI. La PR n'est pas fusionnée dans `main`.


### GAMEPLAY-LAB-01 — Restauration documentaire et preuve CI distante (2026-12-02)

- Restauration intégrale du document maître au commit `eab074a2884383b7846112c7368110cf9915d59a` : contenu de main conservé à l'identique, deux registres du laboratoire et rapport Work conservés ; comparaison avec la base : 26 lignes ajoutées, aucune supprimée.
- Preuve distante sur ce commit : LAB-CHECK run `46939119089`, job `143668561609`, https://github.com/Henolos/litd/actions/runs/46939119089 ; onze workflows réussis. Journaux lus : `No known vulnerabilities found`, installation des dépendances verrouillées réussie, `LAB_INTEGRITY_OK`, `Ran 28 tests in 1.450s`, `LAB_UNITTESTS_OK 28/28`. Workflow configuré Python 3.13, Ubuntu 24.04. Ces preuves remplacent la réserve antérieure d'absence de CI distante, sans valider les scénarios historiques complets, Windows, le confinement système ou le gameplay Godot.
- PR #682 ouverte, brouillon, fusionnable et non fusionnée lors du contrôle. PR #683 également ouverte et non fusionnée ; workflow absent de main mais exécution pull_request réussie sur #682. Recommandation provisoire : conserver #683 sans fusion séparée jusqu'à décision de clôture de #682. Aucune fusion autorisée ici.


### GAMEPLAY-LAB-01 — Extension expérimentale et recette distante (2026-12-02)

- Contrat COM-BENCH : `gameplay_lab/registry/com-bench-contract.md` (c81a80d). Orchestrateur commun `gameplay_lab/campaign.py` (84f132d), adaptateur `gameplay_lab/registry_adapter.py` (5d4e8f2), manifeste expérimental `gameplay_lab/manifest_experimental.json` (f968380), actuellement vide ; sources futures sous `gameplay_lab/experimental/`. Manifeste historique et sources historiques inchangés par ces modifications. Exécution Python/Linux avec jsonschema et dépendances verrouillées ; mode expérimental explicite, aucun scénario activé.
- Tests d'isolation : `gameplay_lab/test_experimental.py` (6924112) ; workflow `.github/workflows/lab-check.yml` (11d42e2) vérifie les 28 identifiants historiques et exécute la suite entière. Preuve distante au commit `11d42e25f9b66791934963865d8b54305d683ea6`, run 46960014135, job 143745053873 : LAB_INTEGRITY_OK, LAB_BASELINE_OK 28/28, LAB_UNITTESTS_OK 34/34, 2.132 s, aucune vulnérabilité connue signalée. Dix workflows réussis, contrôle équipements encore en cours lors de la lecture. https://github.com/Henolos/litd/actions/runs/46960014135
- Réserves : tests sur fixtures, pas de confinement système, pas de validation Windows ou Godot, pas de simulation COM-BENCH. Les identifiants des tests ne garantissent pas l'immuabilité de leurs assertions. Rechercher les références techniques avant les prochains choix ; contrôleur indépendant à implémenter et tester avec fixtures négatives. Aucune fusion ni adoption de règle de gameplay.


### GAMEPLAY-LAB-01 — Preuve CI actualisée (2026-12-03)

- Mise à jour du constat précédent, qui était exact au moment de sa rédaction mais est désormais dépassé : le run GitHub Actions `LAB-CHECK` n° 47058622448, job 144088193299, a terminé avec succès le 3 décembre 2026 sur la PR #682 (événement `pull_request`, commit de fusion de test `5654a0e9cff57ff670565e00f89204d4ca88a3a4`, tête de branche `1ad9c58b3af2da94851a49e06cb875f2ee513d04`). Journal : https://github.com/Henolos/litd/actions/runs/47058622448.
- Preuves du journal : `No known vulnerabilities found` pour l’audit PyPI des dépendances verrouillées ; installation avec hashes réussie ; `LAB_INTEGRITY_OK` et 17/17 empreintes historiques vérifiées ; `LAB_BASELINE_OK 28/28` ; `LAB_UNITTESTS_OK 77/77` (77 tests réussis, 1,225 s, Python 3.13.18, Ubuntu 24.04.5). Les 77 tests couvrent les tests d’unité et des fixtures du laboratoire ; ils ne constituent pas une exécution complète des anciens scénarios de gameplay.
- État GitHub observé après ce run : PR #682 ouverte, brouillon, fusionnable et non fusionnée ; PR #683 ouverte, brouillon, fusionnable et non fusionnée. Le fichier `.github/workflows/lab-check.yml` reste absent de `main` (404 confirmé) : ne pas confondre le run `pull_request` réussi avec la disponibilité d’un lancement manuel `workflow_dispatch` depuis la branche par défaut.
- Périmètre effectivement validé : intégrité des sources historiques, audit des dépendances épinglées et suite automatisée sous Linux/Python 3.13. Restent hors preuve : exécution de l’ensemble du corpus historique, confinement système dédié, validation Windows, raccordement ou recette dans Godot et validation d’un changement de règle gameplay. Aucun changement de règle ou d’implémentation gameplay n’est inclus dans cette mise à jour.
- Suite de clôture : conserver les deux PR sans fusion automatique ; terminer la revue humaine des PR avant toute fusion. Le lab peut servir de banc d’essai sur des sources vérifiées et dans un environnement de confiance pendant le chantier suivant; il ne constitue pas une sandbox système.


### GAMEPLAY-LAB-01 — Relance après actualisation documentaire (2026-12-03)

- Après actualisation du README et du contrat COM-BENCH, LAB-CHECK run 47065209113, job 144110332002, a réussi sur la tête PR #682 `1ace6661d31167c40c72c8383dcc1923295e1f1a`. Journal : https://github.com/Henolos/litd/actions/runs/47065209113.
- Confirmation du journal : audit sans vulnérabilité connue signalée, `LAB_INTEGRITY_OK`, `LAB_BASELINE_OK 28/28`, `LAB_UNITTESTS_OK 77/77` (1,399 s). Ce run valide également les mises à jour documentaires sous le workflow actuel.
- PR #682 reste ouverte, en brouillon, fusionnable et non fusionnée; PR #683 reste ouverte, en brouillon, fusionnable et non fusionnée. Aucune revue n’a été soumise. Les deux descriptifs de PR et le README pointent maintenant vers les preuves à jour.

### GAMEPLAY-LAB-01 — Validation après correction du README (2026-12-03)

- Après correction du lien de preuve dans le README, LAB-CHECK run 47065545388, job 144111491159, a réussi sur la tête PR #682 `8f13992656d61e07fe9d566b662a8ef4eff74810`. Journal : https://github.com/Henolos/litd/actions/runs/47065545388.
- Le journal confirme : audit sans vulnérabilité connue signalée, `LAB_INTEGRITY_OK`, `LAB_BASELINE_OK 28/28`, `LAB_UNITTESTS_OK 77/77` (2,107 s). Il couvre l’état du laboratoire après correction de ses notices README et COM-BENCH.
- Les PR #682 et #683 sont toujours ouvertes, en brouillon, fusionnables et non fusionnées; aucune revue n’a été soumise. La preuve valide l’intégrité et les tests automatisés du banc, pas l’ensemble des scénarios historiques ni l’intégration Godot/Windows.


---

## GAMEPLAY-LAB-01 — État après fusion (2026-12-03)

- **Fusion vérifiée :** PR #682 fusionnée dans `main` le 3 décembre 2026 ; commit de fusion `c257be2b865aff4a01dc02538a7d90f46be3112a`. Les entrées historiques antérieures qui indiquent « PR ouverte/non fusionnée » décrivent leur état au moment de leur rédaction ; cette présente entrée est l'état courant.
- **Preuve CI distante :** run `LAB-CHECK` 47065545388, job 144111491159, sur la référence de test de fusion de la PR avant la fusion. Le journal confirme `LAB_INTEGRITY_OK`, 17/17 empreintes historiques, `LAB_BASELINE_OK 28/28`, `LAB_UNITTESTS_OK 77/77`, installation avec hashes réussie et aucun avis de vulnérabilité connu signalé par pip-audit. Aucun run `LAB-CHECK` distinct sur le commit de fusion n'est enregistré ici.
- **Portée :** intégrité du laboratoire, dépendances épinglées et tests unitaires/fixtures sous Linux et Python 3.13. Cela ne valide pas l'ensemble du corpus historique, la recette dans Godot, Windows, le confinement système, ni les scénarios COM-BENCH T01–T12.
- **Prochaine étape :** rendre T01–T12 exécutables et comparables avec les entrées, graines, états initiaux, métriques, invariants et critères de défaillance définis et versionnés. Les manques par scénario sont listés dans `gameplay_lab/registry/com-bench-contract.md`. Les paramètres de candidats restent des hypothèses; aucun candidat ni changement de règle gameplay n'est adopté.
- **Méthode :** les tests métamorphiques peuvent vérifier des relations de cohérence d'un modèle de simulation, mais ne prouvent pas à eux seuls sa fidélité au gameplay attendu. Référence primaire : Raunak et Olsen (NIST/IEEE, 2021), https://doi.org/10.1109/MET52542.2021.00015.

**Statut du chantier GAMEPLAY-LAB-01 : 🟡 À CONSOLIDER.** L'infrastructure est intégrée ; l'expérimentation T01–T12 et les validations multiplateformes restent ouvertes. Aucun pourcentage chiffré n'est établi, faute de critères de pondération validés.


---

## GAMEPLAY-LAB-01 — synthetic AFF test kernel (2026-12-03)

- **Scope:** isolated unit-level harness for selected AFF invariants T01–T03; no gameplay balance values adopted, no Godot or SaveManager changes, no candidate scoring, and no experimental scenario enabled.
- **Tool:** `gameplay_lab/experimental/com_bench_affliction_model.py`; fixtures: `gameplay_lab/test_com_bench_affliction_model.py`. Contract: `gameplay_lab/registry/com-bench-contract.md`.
- **Revision:** branch `test/gameplay-lab-affliction-core-20261203`; PR [#687](https://github.com/Henolos/litd/pull/687), draft, open, mergeable, not merged. Tested branch head `4b0fc8a172ff4d52114cf195c7386ca1fb637db0`; base `main` `c257be2b865aff4a01dc02538a7d90f46be3112a`.
- **Remote validation:** LAB-CHECK run [47078063376](https://github.com/Henolos/litd/actions/runs/47078063376), job `144154423825`, succeeded on test merge commit `71ce2f36b6353f81894ce29a287ad7dcc6cf8b62`, combining the tested head and base above. The log reports `LAB_INTEGRITY_OK`, `LAB_BASELINE_OK 28/28`, `LAB_UNITTESTS_OK 82/82` (1.572 s), and no known vulnerabilities in the locked dependency audit.
- **Repository CI:** run [47078063294](https://github.com/Henolos/litd/actions/runs/47078063294) succeeded; Python quality and Godot smoke jobs passed. This is repository quality/smoke evidence, not gameplay validation.
- **Local verification:** 5/5 new unittest fixtures passed on Python 3.12.16; `py_compile` passed.
- **Test-value boundary:** fixture durations, intensities, stack cap, and sub-threshold reduction are synthetic harness inputs, not canonical game parameters. The potency threshold and reduction curve remain unresolved.
- **Remaining:** review the meaning and coverage of the invariants before any balance values or gameplay campaign are introduced. Keep COM-BENCH disabled, preserve historical sources, and do not merge without the required human review.


### LAB-CHECK — clôture vérifiée (2026-12-04)
Workflow `.github/workflows/lab-check.yml` présent sur main `c257be2b865aff4a01dc02538a7d90f46be3112a`. Run manuel https://github.com/Henolos/litd/actions/runs/47175971666, job 144501787734 : succès, 17/17 empreintes, 28/28 baseline, 77/77 tests (1,616 s), audit et installation réussis. PR #683 fermée sans fusion. Les entrées antérieures décrivent leur état historique. Consolidation documentaire #686/#687 sans changement de règles ni activation COM-BENCH. Avant de proposer les prochains choix, effectuer une recherche Internet pertinente et présenter les sources consultées.



---
## COM-BENCH — Caractéristiques fondamentales (30 novembre 2026)

**VALIDÉ EN CONCEPTION par décision explicite de l'utilisateur :**

| Caractéristique | Fonction principale validée |
|---|---|
| Force | Puissance physique et poussées |
| Constitution | Points de vie et robustesse corporelle |
| Dextérité | Précision des gestes et des attaques physiques |
| Agilité | Esquive, initiative et mobilité |
| Intelligence | Puissance magique |
| Chance | Taux de critique et de butin exceptionnel |

**VALIDÉ EN CONCEPTION — décision complémentaire du 30 novembre 2026 :** suppression de l’Endurance comme caractéristique fondamentale (option D). Le référentiel comporte exactement les six caractéristiques ci-dessus. Cette suppression ne tranche pas l’existence éventuelle d’un système de fatigue distinct. Les fonctions secondaires, coefficients, plafonds, modalités de chance collective et formules restent à arbitrer. Les principes de progression et l’échelle sont précisés ci-dessous. Cette décision ne réintroduit aucune ancienne statistique ni aucun ancien ennemi. Elle ne modifie pas V4.2 : un PA par combattant et par tour, héros comme ennemis ; les propositions expérimentales à plusieurs PA ne constituent pas une règle de LITD. Les règles de fiche de caractéristiques (valeur effective puis détail des contributions) restent applicables. Aucune implémentation ni validation technique n'est revendiquée.

### Progression des caractéristiques — décision validée du 30 novembre 2026

- Échelle de référence : 1 à 20, sans préjuger du plafond absolu.
- Attribution libre des points de caractéristiques obtenus par niveau ; bonus d’équipements et d’événements autorisés.
- Plafond définitif, budget initial et nombre de points gagnés par niveau : à déterminer après simulation.
- Répartition initiale des héros recrutés : à déterminer.
- Les points de caractéristiques ne sont pas assimilés aux points de compétence ou aux emplacements passifs. Les règles existantes d’héritage du niveau et les éventuelles contraintes de classe devront être réconciliées explicitement avant implémentation ; aucun changement implicite de ces règles.
- Aucune valeur expérimentale antérieure n’est validée par cette décision. Aucun benchmark ni changement moteur réalisé.

### Principes offensifs et maîtrise — décision validée du 30 novembre 2026

- Puissance physique déterminée par la force, l’arme, sa maîtrise et la compétence utilisée.
- Influence variable des caractéristiques selon les familles d’armes ; la dextérité contribue aux dégâts de certaines armes, en plus de la précision.
- Intelligence déterminant la puissance des dégâts, soins et protections magiques.
- Précision magique dépendant de la maîtrise du sort ; précision physique dépendant de la dextérité et de la maîtrise.
- Difficulté de précision variable selon la zone anatomique.
- Taux de critique déterminé par la chance ; multiplicateur critique dépendant de l’arme ou de la compétence ; effets critiques supplémentaires selon l’attaque et la cible.
- Pénétration dépendant des armes, sorts et compétences.
- Une mécanique de maîtrise des armes et des sorts est obligatoire, distincte des six caractéristiques fondamentales. Étudier son articulation avec la maîtrise individuelle déjà documentée (situations résolues, contributions significatives, jalons, succession), sans créer de système parallèle ni réactiver les clauses historiques suspendues de classes, maîtrise et emplacements. Granularité, acquisition, seuils, effets, plafonds et règles de transfert à préciser explicitement avant implémentation.
- Critiques sur les soins : à étudier. Aucun coefficient, formule, liste de familles d’armes, effet critique particulier ou barème de maîtrise n’est validé ici. V4.2 (un PA par tour) demeure inchangée.

### Double maîtrise des armes — précision utilisateur du 30 novembre 2026

- Chaque classe de héros utilise une famille d’armes associée, pour simplifier le système.
- La maîtrise des armes comporte deux niveaux distincts : maîtrise générale de la famille d’armes et maîtrise spécifique de l’arme utilisée.
- La maîtrise individuelle des sorts demeure applicable. Une éventuelle maîtrise générale par école magique n’est pas arbitrée.
- Effets respectifs, barèmes de progression, transfert, changement de classe et coefficients restent à définir. Les principes d’acquisition et d’identité sont précisés ci-dessous. Aucun système parallèle n’est validé.

### Acquisition et identité des maîtrises — décision validée du 30 novembre 2026

- Maîtrise spécifique hybride et individuelle : par modèle pour les armes ordinaires, par exemplaire pour les armes uniques ; aucune mutualisation de l’expérience entre héros.
- La maîtrise spécifique progresse plus rapidement que la maîtrise générale de la famille ; vitesses et seuils exacts à déterminer.
- Acquisition des maîtrises exclusivement en combat réel. L’entraînement à la Guilde ou au refuge ne confère aucun crédit de maîtrise ; cette décision prévaut sur la disposition historique d’entraînement complémentaire pour ces maîtrises.
- Maîtrise individuelle des sorts maintenue ; maîtrise générale magique à étudier ultérieurement.
- Critères de combat réel, contributions admissibles, prévention des répétitions artificielles, classification des armes uniques, conservation et effets numériques restent à préciser. Aucun benchmark ni changement moteur réalisé.

### Effets, acquisition et conservation des maîtrises — décision validée du 30 novembre 2026

- Progression selon la contribution réelle des actions en combat ; gain réduit lors des attaques manquées ; bonus pour les actions particulièrement efficaces. Les critères et barèmes restent à définir, sans crédit d’entraînement ni exploitation artificielle.
- Les maîtrises influencent les dégâts et la précision ; la maîtrise générale améliore les techniques de la famille d’armes ; la maîtrise spécifique améliore les techniques propres à l’arme et peut débloquer des propriétés propres aux armes.
- La maîtrise acquise est conservée lorsque l’arme est vendue ou perdue, selon son identité de modèle ordinaire ou d’exemplaire unique. Aucune transmission de maîtrise entre héros et aucune diminution avec le temps.
- La mort définitive entraîne la perte des maîtrises personnelles du héros concerné ; aucune perte des maîtrises des survivants ni des connaissances collectives n’est impliquée.
- Ces décisions précisent les principes précédents d’acquisition, d’effets et de conservation. Seuils, coefficients, conditions de déblocage, changement de classe, critères anti-abus et maîtrise générale magique restent à arbitrer. Aucun barème historique n’est réactivé ; aucune implémentation ou simulation n’est revendiquée.

### Équilibrage conjoint et report des barèmes de maîtrise — décision du 30 novembre 2026

- Les barèmes numériques de maîtrise sont reportés aux simulations COM-BENCH : comparer progression continue, par paliers et hybride ; nombres de paliers, courbes, ratios de vitesse spécifique/générale, gains sur échec, bonus d’efficacité, difficulté, plafonds et seuils de déblocage. Les exemples précédemment proposés (3/5/7/10 paliers, ratios 1,5/2/3/5, gains sur échec 10/25/50 %) sont uniquement des candidats expérimentaux, non des valeurs validées.
- Équilibrer conjointement caractéristiques, maîtrise, compétences, équipements, défense et anatomie avant de fixer les coefficients. Préserver les règles fonctionnelles validées, notamment acquisition en combat réel et un PA par combattant et par tour.
- Reprendre la conception des statistiques défensives avant fixation des barèmes. Aucun benchmark, changement moteur ou résultat technique n’est revendiqué.

### Principes défensifs — décision validée du 30 novembre 2026

- Points de vie maximum déterminés par la constitution ; intégrité corporelle distincte des points de vie généraux.
- Esquive déterminée par l’agilité ; parade influencée par la dextérité, l’arme et la maîtrise ; blocage influencé par la force, l’équipement et la maîtrise.
- Protection physique localisée selon la couverture des équipements ; protection magique apportée par les équipements et effets magiques.
- Robustesse corporelle influencée par la constitution ; stabilité influencée par la force, l’agilité, la masse et la posture.
- Résistances et vulnérabilités dépendant également de l’anatomie et de la nature des créatures.
- Les dix principes sont validés en conception. Formules, seuils, ordre de résolution, cumul des défenses, conditions de déclenchement, représentation de l’intégrité locale et modalités de réaction restent à arbitrer. V4.2 (un PA par combattant et par tour) et CIB-19 (exclusion de la simulation spécifique des organes vitaux) restent applicables. Aucune ancienne statistique n’est réintroduite ; aucune implémentation ni simulation n’est revendiquée.

### Prédispositions défensives des classes — décision validée du 30 novembre 2026

- Chaque classe possède des prédispositions propres à l’esquive, à la parade et au blocage.
- Ces prédispositions favorisent certaines défenses sans interdire systématiquement les autres.
- Les caractéristiques individuelles influencent les capacités défensives ; les équipements et maîtrises les modifient ; les blessures et postures les influencent également.
- Les prédispositions et coefficients de chaque classe seront déterminés lors de leur conception et des simulations.
- Les six principes sont validés en conception. Ils complètent les principes défensifs précédents sans réintroduire les anciens catalogues de classes ni modifier V4.2 (un PA par combattant et par tour). Choix automatique de la défense, déclenchement actif/passif, cumul, compatibilité contextuelle et formules restent à arbitrer. Aucun changement moteur ni simulation réalisé.

### Modalités défensives — décision validée du 30 novembre 2026

- Défenses passives et techniques défensives actives utilisant le PA du combattant. V4.2 demeure applicable : un seul PA par combattant et par tour ; aucune action active supplémentaire gratuite n’est autorisée par cette décision.
- Cumul des défenses à déterminer après simulation.
- Compatibilité entre attaque et défense déterminée par les propriétés de l’attaque et les capacités du défenseur.
- Ces décisions complètent les prédispositions défensives des classes et les dix principes défensifs. Choix automatique, ordre de résolution, conditions précises, coefficients et durée des techniques restent à arbitrer. Aucun benchmark ni changement moteur réalisé.

### Sélection des défenses passives — décision validée du 30 novembre 2026

- Sélection automatique des défenses passives, sans choix manuel à chaque attaque. La classe détermine prioritairement la manière de se défendre ; les capacités individuelles du héros en affinent l’efficacité. Cette règle remplace le modèle D antérieur dans lequel la classe était un facteur contextuel parmi les autres.
- Orientations validées : guerrier, blocage ; assassin, esquive ; bretteur, parade ; magicien, défense selon sa magie, ses compétences acquises et la répartition de ses points de compétence. Ces orientations ne réactivent aucun ancien catalogue de classes.
- Caractéristiques, équipements, maîtrises, compétences, blessures et posture modulent la défense. La compatibilité avec les propriétés de l’attaque demeure obligatoire ; les règles de recours à une défense secondaire et de protection magique sont précisées ci-dessous.
- La sélection ne garantit pas la réussite de la défense. Les techniques défensives actives utilisent toujours le PA conformément à V4.2.
- Cumul à déterminer après simulation ; algorithme de sélection, probabilités, ordre de résolution et durée des techniques actives restent à arbitrer. Aucun changement moteur ni simulation réalisé.

### Défenses secondaires et protections magiques — décision validée du 30 novembre 2026

- La défense naturelle de classe se déclenche automatiquement à chaque attaque compatible, sans intervention du joueur ni consommation de PA. Son déclenchement ne garantit pas sa réussite.
- Si la défense principale est possible mais échoue, appliquer les conséquences de l’attaque sans seconde tentative défensive automatique. Si elle est impossible, tenter automatiquement une défense secondaire compatible avec l’attaque et les capacités du combattant, sans PA. En l’absence de défense compatible, aucune tentative de ce type n’est possible.
- La défense secondaire dépend des capacités individuelles, sans bonus artificiel de classe. Exemple : bretteur désarmé ou guerrier confronté à une attaque impossible à bloquer pouvant tenter une esquive compatible.
- Pour les magiciens : protections magiques passives automatiques selon les compétences et effets disponibles ; sorts et techniques défensives actifs consommant le PA ; défense physique secondaire compatible selon capacités et équipement.
- Ces règles ne fixent ni les probabilités, ni les coefficients, ni le cumul des protections, ni l’ordre de résolution détaillé : ces éléments restent à étudier par simulation. V4.2 demeure applicable. Aucun changement moteur ni benchmark réalisé.

### Moyens d’exécution de la défense naturelle — décision validée du 30 novembre 2026

- La classe détermine le type de défense naturelle, non un équipement unique pour son exécution. Avant de recourir à une défense secondaire, vérifier si la défense naturelle reste réalisable par un autre moyen compatible avec l’anatomie, l’équipement, les maîtrises et l’attaque.
- Exemple : un guerrier bloque prioritairement avec son bouclier ; si le bras portant le bouclier est amputé, il peut encore bloquer avec son arme si celle-ci et ses capacités restantes le permettent. Si aucun moyen de blocage n’est réalisable, appliquer la règle de défense secondaire déjà validée. Un échec de blocage ne donne pas droit à une nouvelle tentative automatique.
- Le blocage avec une arme et la parade constituent deux mécanismes distincts. Leurs conditions détaillées et différences d’efficacité seront étudiées en simulation.
- Règle applicable aux héros et ennemis, sans PA supplémentaire pour les défenses passives. Aucun changement moteur ni benchmark réalisé.

### Influence des blessures localisées sur les défenses — décision validée du 30 novembre 2026

- Pour tous les héros et ennemis, la localisation et la gravité des blessures réduisent progressivement l’efficacité des défenses dont l’exécution dépend des fonctions corporelles atteintes, jusqu’à leur impossibilité si ces fonctions sont perdues.
- Exemples : bras blessé du bretteur, parade affaiblie ; jambes blessées de l’assassin, esquive affaiblie ; bras portant le bouclier blessé du guerrier, blocage affaibli. Les protections magiques ne sont affectées que si la blessure entrave effectivement leur exécution.
- La défense naturelle reste prioritaire tant qu’elle est réalisable, même affaiblie. Si un moyen devient impossible, vérifier les autres moyens de la même défense avant le recours à une défense secondaire compatible. Aucun second essai automatique après un échec.
- Les pénalités, seuils fonctionnels et interactions seront déterminés par simulation selon l’anatomie et les capacités du combattant. V4.2 et CIB-19 restent applicables. Aucun changement moteur ni benchmark réalisé.

### Initiative dynamique déterministe — décision validée du 30 novembre 2026

- Cette décision remplace la composante aléatoire du modèle E du 26 novembre et les dispositions INIT-07, INIT-11, INIT-12, INIT-18 et INIT-19 relatives aux tirages. Les autres règles INIT restent applicables.
- Recalcul au début de chaque round, ordre visible et verrouillé pendant le round. L’initiative dépend de l’agilité, du poids et de l’encombrement de l’équipement, des blessures, de la fatigue, des compétences et des effets magiques. Aucun tirage aléatoire dans le calcul ou le départage.
- À initiative égale : priorité à la meilleure agilité, puis au moindre encombrement, puis à un identifiant stable attribué au début du combat. Vérifier par simulation l’absence de biais systématique entre héros et ennemis ; modalités d’attribution des identifiants des arrivants à préciser.
- Conserver l’ordre du round et les données nécessaires au départage dans la sauvegarde ; aucun recalcul artificiel à la reprise. Le bonus collectif léger de guet-apens déjoué reste limité au premier round. Aucun PA supplémentaire.
- Formules, coefficients et vérifications d’équilibrage restent ouverts. Aucun changement moteur ni benchmark réalisé.

### Rattachement des capacités physiques aux caractéristiques fondamentales — décision validée du 30 novembre 2026

- Agilité : mobilité, esquive, initiative.
- Force : stabilité physique, puissance de projection, blocage.
- Constitution : robustesse, points de vie, résistance aux déplacements forcés.
- Dextérité : précision, parade.
- Ces rattachements désignent les caractéristiques principales, sans exclusivité ni création de nouvelles caractéristiques indépendantes. La résistance aux projections dépend notamment aussi de la force, de la masse corporelle et des appuis ; la stabilité reste modulée par l’agilité, la masse, l’anatomie et la posture. Blessures localisées, équipement, compétences et effets pertinents modifient les capacités selon leur faisabilité réelle.
- Complète les règles MOB, COL et les défenses validées ; aucun changement du coût des déplacements ni de l’économie de PA. Formules, coefficients et interactions quantitatives à vérifier en simulation. Aucun nouveau catalogue de compétences ni changement moteur.

### Puissance, maîtrise et résistances magiques — décision validée du 30 novembre 2026

- Intelligence : puissance des sorts offensifs, curatifs et défensifs (dégâts, soins, protections).
- Maîtrise individuelle du sort : précision, efficacité et progression de son utilisation ; aucune maîtrise générale par école arbitrée ici.
- Constitution : résistance corporelle aux conséquences physiques des attaques magiques, selon leur nature ; aucune immunité universelle aux effets magiques.
- Équipements, compétences et protections spécifiques : résistance aux dégâts et aux afflictions magiques selon leurs propriétés, la nature de la cible et la compatibilité de la protection. Distinguer résistance aux dégâts et aux afflictions conformément à AFF-08.
- L’intelligence ne confère pas automatiquement une résistance magique universelle. Les règles de défense passive et active, de blessures localisées et de PA restent applicables.
- Formules, coefficients, seuils et interactions quantitatives restent à déterminer et vérifier en simulation. Aucun changement moteur ni nouveau catalogue de sorts.

### Double maîtrise magique — décision validée du 30 novembre 2026

- Deux niveaux individuels par personnage : maîtrise générale d’une école de magie et maîtrise spécifique de chaque sort. Cette décision clôt l’arbitrage précédemment ouvert sur la maîtrise générale magique.
- La maîtrise d’école améliore les capacités communes aux sorts de cette école ; la maîtrise spécifique améliore la puissance, la précision et l’efficacité du sort selon sa nature, en complément de l’intelligence et des règles magiques validées.
- La maîtrise spécifique progresse plus rapidement que celle de l’école. Acquisition exclusivement en combat réel, proportionnée à la contribution effective ; une utilisation ratée apporte moins de progression qu’une utilisation réussie. Les sorts offensifs, curatifs et défensifs sont concernés.
- Des évolutions et techniques spécifiques peuvent être débloquées par les maîtrises, dans le respect des arbres de compétences. Réutiliser le principe de double maîtrise des armes sans créer de système parallèle.
- Écoles, seuils, coefficients, plafonds et modalités détaillées de progression à définir et vérifier par simulation. Aucun catalogue de sorts ni changement moteur validé ici.

### Économie des sorts et contrepartie de puissance — décision du 30 novembre 2026

- Aucun système de mana : le PA est l’unique ressource d’action nécessaire au lancement des sorts, conformément à V4.2 (un PA par combattant et par tour). Aucun coût supplémentaire en mana ni réserve magique dédiée.
- Principe retenu pour l’équilibrage : au-delà d’un seuil de puissance du sort, appliquer un malus de précision proportionnel au dépassement. La maîtrise individuelle du sort demeure un facteur de précision.
- Le rattachement du seuil à la maîtrise d’école, la distinction quantitative entre puissance intrinsèque et effective, les coefficients et les modalités détaillées par sort restent à arbitrer et à simuler. Les catégories d’échec autorisées sont validées ci-dessous. Aucun barème expérimental validé.
- Aucun changement moteur ni simulation réalisé.

### Conséquences des échecs magiques — décision validée du 30 novembre 2026

- Conséquences autorisées : échec total, efficacité réduite, déviation, tir allié, contrecoup magique, durée réduite et effet indésirable.
- Les conséquences sont propres à chaque sort, selon sa nature ; cette liste n’impose pas que chaque sort puisse produire toutes ces conséquences.
- Le PA reste consommé en cas d’échec, conformément à V4.2. Aucun remboursement de PA ni coût en mana.
- Les conséquences précises par sort, leurs conditions, probabilités, intensités et éventuels cumuls restent à définir et à vérifier par simulation. Aucun changement moteur ni simulation réalisé.

### Conditions d’incantation — décision validée du 30 novembre 2026

- Chaque sort possède ses propres conditions d’incantation : gestuelles, vocales, mentales, instrumentales ou combinées.
- Les blessures réduisent les capacités d’incantation concernées ; les amputations empêchent les gestes anatomiquement impossibles. Les afflictions perturbent les incantations selon leur nature.
- Les équipements influencent ou conditionnent certains sorts ; la posture et la stabilité influencent certains sorts.
- Si le sort est impossible avant son lancement, le PA est conservé. Si le sort est lancé mais échoue, le PA est consommé, conformément à V4.2 et aux conséquences d’échec validées. Aucun mana ni PA supplémentaire.
- Ces règles s’appliquent identiquement aux héros et aux ennemis, selon leurs capacités et leur anatomie. Les règles ANA, AFF et les principes de maîtrise restent applicables.
- Exigences détaillées par sort, effets quantitatifs des blessures et afflictions, seuils et coefficients restent à définir et à simuler. Aucun changement moteur ni simulation réalisé.

### Familles de dégâts, protections et résistances — décision validée du 30 novembre 2026

- Types physiques validés : tranchants, perforants et contondants.
- Autres types validés : feu, froid, foudre, acide et poison. Une attaque peut combiner plusieurs types de dégâts.
- Distinguer dégâts directs, dégâts persistants et afflictions ; la persistance décrit un mode d’application et non une nature supplémentaire de dégâts. AFF-01 à AFF-20 restent applicables, notamment AFF-08 distinguant résistance aux dégâts et résistance aux afflictions.
- Les protections varient selon les matériaux et leur couverture ; les résistances varient selon l’anatomie et la nature des créatures. Conserver les règles existantes relatives à la vulnérabilité du métal à la foudre, du bois au feu, à la conductivité des métaux et aux rebonds électriques. CIB-19 reste applicable : aucun système spécifique de ciblage des organes internes vitaux.
- Magie arcanique, spirituelle et psychique : catégories candidates restant à étudier, non validées.
- La matrice qualitative des matériaux, les associations détaillées dégâts/afflictions, l’ordre de résolution, les coefficients, les cumuls et les seuils restent à arbitrer et à simuler. Aucun changement moteur ni simulation réalisé.

### Protections, résistances, vulnérabilités, immunités et pénétration — décision validée du 30 novembre 2026

- Protection anatomique naturelle, protection localisée par les équipements et protection magique.
- Résistances spécifiques à chaque type de dégâts ; résistances aux afflictions indépendantes des résistances aux dégâts, conformément à AFF-08.
- Vulnérabilités anatomiques, matérielles et magiques ; immunités spécifiques selon la nature des créatures, conformément à AFF-07.
- Pénétration physique et magique, limitée aux protections compatibles. Une pénétration ordinaire ne permet pas de contourner une immunité.
- Plusieurs sources de protection et de résistance peuvent se cumuler. Les modalités de cumul, plafonds et interactions restent à déterminer par simulation ; aucune addition ou multiplication systématique n’est validée.
- Règles identiques pour les héros et les ennemis, selon leurs propriétés respectives. Conserver les règles de couverture anatomique, de matériaux, de défense naturelle, de vulnérabilités et de rebonds électriques déjà validées.
- Les douze principes sont validés en conception. Formules, coefficients, ordre de résolution et paramètres restent à déterminer et à vérifier par simulation ; le calculateur illustratif ne constitue pas un barème validé. Aucun changement moteur ni simulation réalisé.

### Approfondissement des afflictions — suivi COM-BENCH du 30 novembre 2026

- Socle validé conservé : REFONTE-COMP-01 bloc 08, modèle D, AFF-01 à AFF-20 ; FIN-18 pour la persistance après combat ; ANA, INIT, ARCH-12 et règles de protections/résistances validées. Aucun système parallèle.
- Catalogue de référence existant conservé : brûlure, poison, gel, paralysie, saignement, confusion, silence, corrosion, aveuglement, fracture. La foudre est une nature de dégâts pouvant notamment déclencher la paralysie ; conserver les règles de rebonds existantes.
- Programme d’étude : conditions de déclenchement, intensités et durées distinctes, cumuls et aggravations, interactions et propagations, conséquences anatomiques, purification/neutralisation/guérison, persistance et progression après combat. Les modalités précises par affliction restent à arbitrer.
- Candidats à étudier, NON VALIDÉS : brûlure (dégâts périodiques de feu), poison (dégâts périodiques toxiques), gel (mobilité réduite), paralysie (fonctions concernées perturbées), saignement (perte périodique de PV), confusion (concentration perturbée), silence (incantations vocales empêchées), corrosion (protection compatible affaiblie, sans introduire d’usure générale), aveuglement (visée perturbée), fracture (capacités anatomiques réduites). Ne pas assimiler ces exemples à des règles définitives ni imposer un déclenchement automatique.
- À comparer par simulation : renouvellement de durée, augmentation d’intensité, instances indépendantes plafonnées et remplacement par effet plus fort ; moments de résolution et traitements compatibles ; prévention des contrôles infinis et des boucles de propagation ; conservation des sources et reprise exacte de sauvegarde. Aucun coefficient ni changement moteur validé ou testé.

### Afflictions : règle transversale, saignement, brûlure, poison et gel — décisions validées du 30 novembre 2026

- Règle transversale : aucune affliction ne modifie ni ne perturbe directement les compétences acquises ou leur niveau de maîtrise. Seules les fonctions concernées et les conditions réelles d’exécution des actions peuvent être affectées ; une action impossible faute de conditions réunies ne constitue pas une perte de compétence. Cette clarification prévaut sur toute formulation antérieure ambiguë, notamment concernant les incantations.
- Saignement : déclenchement principalement par dégâts tranchants ou perforants ; intensité et durée distinctes ; interaction avec protections anatomiques et matériaux compatibles ; arrêt du saignement distinct de la guérison des PV.
- Brûlure : exposition au feu sans déclenchement systématique ; dégâts persistants, intensité et durée indépendantes ; aggravation possible lors de nouvelles expositions ; résistance à la brûlure distincte de celle au feu ; blessures localisées possibles ; extinction sans guérison automatique ; interaction avec le gel à simuler.
- Poison : sources possibles (arme, sort, créature, piège, substance toxique) ; dégâts persistants, intensité et durée indépendantes ; aggravation possible par nouvelle exposition ; résistance à l’empoisonnement distincte de celle aux dégâts toxiques ; immunité selon la nature de la créature ; antidotes spécifiques ou traitements compatibles ; persistance après combat tant que l’effet reste actif. Aucun effet direct sur les compétences ou maîtrises.
- Gel : réduction de mobilité et des gestes réalisables, jusqu’à immobilisation partielle ou totale selon intensité ; localisation anatomique possible ; aggravation lors d’expositions successives au froid ; résistance au gel distincte de celle aux dégâts de froid ; réduction ou suppression par chaleur compatible, sans brûlure automatique.
- Ces décisions remplacent le statut candidat des quatre afflictions concernées dans le programme précédent. AFF-01 à AFF-20 et FIN-18 restent applicables. Coefficients, seuils, modalités précises de cumul et interactions à simuler. Paralysie et autres afflictions restantes non arbitrées en détail. Aucun changement moteur ni simulation réalisé.

### Paralysie — décision validée du 30 novembre 2026

- Paralysie partielle ou totale selon intensité, avec localisation anatomique possible.
- Une action nécessitant une fonction paralysée devient impossible ; aucune modification directe des compétences ou maîtrises.
- Déclenchement possible par la foudre, certains poisons ou sorts, sans automaticité.
- Résistance à la paralysie indépendante de la résistance aux dégâts, notamment de foudre (AFF-08).
- Neutralisation naturelle ou traitement compatible ; plafonnement des cumuls pour empêcher un contrôle indéfiniment renouvelé (AFF-06, AFF-12).
- Durées, seuils, coefficients et modalités de cumul à simuler. Aucun changement moteur ni simulation réalisé.

### Confusion — décision validée du 30 novembre 2026

- Perturbation de la perception ou de la concentration, sans modification directe des compétences acquises ni des maîtrises.
- Erreurs de ciblage ou d’exécution possibles selon intensité, liées aux fonctions affectées ; aucune perte de contrôle ni attaque alliée systématique. Ces conséquences éventuelles restent à étudier par simulation.
- Déclenchement possible par certains sorts, poisons ou capacités de créatures ; intensité et durée indépendantes ; résistance spécifique.
- Aggravation possible avec cumul plafonné ; dissipation naturelle ou traitement compatible.
- AFF-01 à AFF-20 et règle transversale sur les compétences conservées. Seuils, coefficients et modalités détaillées à simuler. Aucun changement moteur ni simulation réalisé.

### Silence — décision validée du 30 novembre 2026

- Impossibilité de prononcer les incantations vocales ; maintien des sorts sans parole lorsque leurs autres conditions sont réunies. Les sorts combinés exigeant une incantation vocale deviennent impossibles.
- Déclenchement possible par certains sorts, afflictions ou blessures affectant la parole ; résistance et immunité spécifiques selon la nature des créatures.
- Intensité et durée indépendantes, cumul plafonné ; dissipation naturelle ou traitement compatible.
- Aucune modification directe des compétences ou maîtrises. Un sort impossible avant lancement ne consomme pas de PA ; les règles existantes sur les actions lancées restent applicables.
- Seuils, coefficients et modalités détaillées à simuler. Aucun changement moteur ni simulation réalisé.

### Corrosion — décision validée du 30 novembre 2026

- Dégradation progressive des équipements et protections anatomiques sensibles ; déclenchement possible par acide, substances, sorts ou créatures.
- Résistance propre au matériau ; localisation possible sur une pièce ou partie du corps ; intensité et durée indépendantes, aggravation possible et cumul plafonné.
- Réduction de l’efficacité des équipements ou protections effectivement endommagés, jusqu’à inutilisabilité éventuelle ; aucune modification directe des compétences ou maîtrises.
- Tout traitement anticorrosion neutralise la corrosion indépendamment du matériau et de l’agent causal. Neutraliser ne répare pas les dommages déjà subis.
- Seuils et coefficients à simuler.

### Traitements par nature d’affliction — précision validée du 30 novembre 2026

- Un traitement contre les brûlures traite toutes les brûlures, quelle que soit leur origine, y compris les brûlures dues au gel. Cette règle complète les décisions antérieures sur brûlure et gel et prévaut sur toute formulation incompatible.
- Distinguer la brûlure due au froid de l’immobilisation par le gel : traiter une brûlure ne signifie pas automatiquement supprimer une autre affliction concomitante. Les modalités de guérison et de neutralisation restent distinctes selon les règles existantes.
- Aucun changement moteur ni simulation réalisé.

### Règle transversale obligatoire — traitements de toutes les afflictions (30 novembre 2026)

- Pour toutes les afflictions, un traitement destiné à une affliction donnée agit indépendamment de son origine, de son agent causal et du mode d’application. Aucun traitement spécifique à une origine n’est requis pour une même affliction.
- Cette règle s’applique aux afflictions existantes et futures et prévaut sur toute formulation antérieure incompatible concernant la compatibilité avec l’origine du mal.
- Les résistances, immunités, intensités et durées restent distinctes ; traiter une affliction ne neutralise pas automatiquement les autres afflictions concomitantes ni ne répare automatiquement les dommages déjà occasionnés. Les modalités et l’efficacité restent à simuler.

### Aveuglement — décision validée du 30 novembre 2026

- Perte partielle ou totale de la vision selon intensité ; localisation possible sur un seul œil.
- Difficultés de ciblage pour les actions nécessitant la vision ; maintien des actions ne nécessitant pas la vue ; prise en compte des sens alternatifs des créatures.
- Intensité et durée indépendantes, cumul plafonné.
- Traitement indépendant de l’origine conformément à la règle transversale ; les lésions anatomiques permanentes ne sont pas automatiquement réparées.
- Aucune modification directe des compétences ni des maîtrises. Seuils et coefficients à simuler ; aucun changement moteur ni simulation réalisé.

### Fracture — décision validée du 30 novembre 2026

- Localisation anatomique précise ; degrés de gravité de la fissure à la fracture complète ; déclenchement possible par impacts, chutes, écrasements ou capacités.
- Résistance selon la structure anatomique ; limitation ou impossibilité des actions nécessitant la partie touchée ; aggravation possible lors de nouveaux traumatismes.
- Traitement indépendant de l’origine ; persistance après combat jusqu’à guérison, stabilisation temporaire possible.
- Aucune modification directe des compétences ou maîtrises. Durées de guérison, seuils et conséquences fonctionnelles à simuler.
- Les dix afflictions de cette série sont désormais validées sur le plan conceptuel. Aucun changement moteur ni simulation réalisé.

### Extension des afflictions et interactions — décisions du 30 novembre 2026

- Ajout validé de deux afflictions : immersion/trempage (eau) et déséquilibre (vent). Le vent doit pouvoir empêcher les créatures volantes de voler. Modalités, seuils, chute éventuelle et distinction immersion/trempage à détailler et valider ; aucun ajout de type de dégâts décidé ici.
- Périmètre : douze afflictions, dont dix détaillées et deux à détailler ; 66 paires distinctes à examiner.
- Cinq catégories d’interactions validées : indépendance par défaut, synergie, aggravation, antagonisme, transformation ; aucune propagation infinie.
- Principe brûlure/gel validé : la chaleur peut réduire le gel, le froid peut réduire une brûlure thermique active sans effacer les lésions ; une brûlure due au froid ne relève pas automatiquement de cette neutralisation. Conditions et coefficients à simuler.
- Règles transversales de traitement indépendant de l’origine et de préservation des compétences applicables. Aucun changement moteur ni simulation réalisé.


### Élément terre et déséquilibre aérien — décisions validées du 30 novembre 2026

- Ajout validé de la terre au catalogue élémentaire de combat : feu, froid, foudre, eau, vent et terre. Les types physiques, acide et poison précédemment validés sont conservés. Les modalités de dégâts de l’eau, du vent et de la terre restent à préciser et à simuler.
- Déséquilibre aérien : trois degrés validés. Faible : perturbation des déplacements aériens ; modéré : impossibilité de décoller ou de maintenir le vol, avec atterrissage forcé ; fort : chute potentielle avec dégâts d’impact. Conséquences selon intensité, masse, anatomie et mode de vol naturel ou magique ; aucune perte de maîtrise du vol.
- Pétrification associée à la terre : affliction candidate, définition détaillée en attente de validation. Le catalogue comprend douze afflictions retenues et une candidate ; 78 paires si cette dernière est validée, contre 66 actuellement.
- Les règles transversales sur les compétences et les traitements indépendants de l’origine restent applicables. Aucun changement moteur ni simulation réalisé.

### Pétrification — décision validée du 30 novembre 2026

- Transformation progressive des tissus en matière minérale ; pétrification localisée, partielle ou totale.
- Restriction progressive des fonctions anatomiques, jusqu’à immobilisation complète en cas de pétrification totale.
- Résistance à la pétrification indépendante de la résistance aux dégâts de terre ; aggravation possible avec cumul plafonné.
- Traitement de la pétrification indépendant de son origine, conformément à la règle transversale ; aucune modification directe des compétences ni des maîtrises acquises.
- Cette validation remplace le statut candidat indiqué précédemment. Catalogue : treize afflictions retenues, onze définies en détail ; immersion/trempage et déséquilibre terrestre à approfondir. 78 paires distinctes à examiner.
- Seuils, durées, coefficients et interactions à simuler. Aucun changement moteur ni simulation réalisé.

### Trempage — décision validée du 30 novembre 2026

- Déclenchement par exposition à l’eau, sans application systématique ; intensité et durée indépendantes.
- Alourdissement possible de certains vêtements et équipements ; vulnérabilité accrue possible au froid et à la foudre.
- Résistance spécifique au trempage ; dissipation naturelle par séchage ou traitement indépendant de l’origine.
- Distinguer trempage, immersion et noyade ; les modalités propres à l’immersion et à la noyade restent à définir. Aucune modification directe des compétences ni des maîtrises.
- Douze afflictions sur treize définies et validées ; déséquilibre terrestre à approfondir. Les coefficients, seuils et interactions restent à simuler. Aucun changement moteur ni simulation réalisé.

### Déséquilibre — décision validée du 30 novembre 2026

- Déclenchement possible par vent, impact, explosion ou perte d’appui ; trois degrés terrestres : déstabilisation, perte d’équilibre, chute.
- Limitation des actions nécessitant une posture stable ; déplacement forcé possible selon la puissance de l’impact.
- Résistance dépendant notamment de la masse, de l’anatomie et des appuis ; aggravation possible avec cumul plafonné.
- Récupération naturelle de l’équilibre ou traitement indépendant de l’origine ; aucune modification directe des compétences ni des maîtrises.
- Conservation des trois degrés de déséquilibre aérien validés précédemment.
- Treize afflictions définies et validées conceptuellement ; 78 paires distinctes à examiner. Seuils, coefficients et interactions à simuler ; aucun changement moteur ni simulation réalisé.

### COM-BENCH V1 — interactions thérapeutiques validées le 30 novembre 2026

- Les interactions thérapeutiques peuvent ralentir, suspendre ou supprimer une affliction sans réparer automatiquement les lésions. Elles s’appliquent aux héros et ennemis selon leurs propriétés et leur anatomie ; seuils et coefficients à simuler.
- Saignement : feu par cautérisation (arrêt local possible, risque de brûlure supplémentaire) ; froid par ralentissement ou suspension temporaire, reprise possible au dégel ; terre par pansement d’argile, neutralisation uniquement tant que le pansement tient, reprise possible si celui-ci se détériore et que la plaie demeure. Le pansement remplace la pétrification comme mécanisme thérapeutique retenu.
- Brûlure : eau pour éteindre une brûlure thermique active ; froid pour réduire celle-ci avec risque de brûlure par le froid en cas d’excès ; feu pour réchauffer progressivement et neutraliser l’exposition au froid responsable d’une brûlure par gel. Pas de réparation automatique des lésions. Les interactions élémentaires dépendent ici du mécanisme causal ; les traitements dédiés restent universels.
- Poison : aucune distinction entre types de poisons pour le traitement. Terre : absorption et neutralisation immédiates ; eau : élimination immédiate ; froid : ralentissement immédiat mais temporaire de la propagation, sans neutralisation ; antidote dédié universel à neutralisation immédiate. Cette décision remplace toute proposition de traitement progressif ou limité à certains poisons. Intensités, durées et efficacité à simuler.
- Trois afflictions sur treize traitées conceptuellement pour les interactions thérapeutiques. Aucun changement Godot ou SaveManager, aucune simulation ni fusion.

### Règle transversale — immédiateté des traitements (30 novembre 2026)

- Pour toutes les afflictions actuelles et futures, les traitements dédiés et les interactions thérapeutiques validées produisent leur effet immédiatement lors de leur application réussie, indépendamment de la variante de l’affliction traitée. Aucun délai de prise d’effet ni élimination progressive par traitement.
- L’immédiateté ne signifie pas nécessairement suppression définitive : réduction, suspension temporaire et neutralisation restent distinctes. Exemple : le pansement d’argile suspend immédiatement le saignement tant qu’il tient ; le froid ralentit immédiatement le poison sans le neutraliser.
- Les interactions élémentaires restent soumises à leurs conditions de déclenchement validées ; les traitements dédiés restent indépendants de l’origine. Les lésions préexistantes ne sont pas automatiquement réparées. Cette règle prévaut sur les formulations antérieures incompatibles relatives au délai d’effet thérapeutique. Seuils et coefficients à simuler.

### Gel — interactions thérapeutiques validées le 30 novembre 2026

- Feu : réduction ou suppression immédiate du gel selon la puissance, avec risque de brûlure en cas d’excès.
- Vent chaud : réduction ou suppression immédiate du gel selon la puissance ; le vent froid peut au contraire aggraver le gel.
- Le dégel ne répare pas automatiquement les lésions anatomiques préexistantes. Règles transversales conservées ; seuils et coefficients à simuler.
- Quatre afflictions sur treize validées pour leurs interactions thérapeutiques. Aucun changement moteur ni simulation.

### Paralysie — interactions thérapeutiques validées le 30 novembre 2026

- Foudre : stimulation nerveuse ou musculaire fictive permettant de réduire ou supprimer immédiatement la paralysie, avec risque d’aggravation si la puissance est excessive.
- Feu : stimulation thermique fictive réduisant immédiatement certaines limitations musculaires liées à la paralysie, indépendamment de son origine.
- Traitement dédié universel et immédiat ; aucune réparation automatique des lésions nerveuses ou musculaires. Seuils et coefficients à simuler.
- Cinq afflictions sur treize validées pour leurs interactions thérapeutiques. Aucun changement moteur ni simulation.

### Confusion — interactions thérapeutiques validées le 30 novembre 2026

- Eau : purification mentale magique réduisant ou supprimant immédiatement la confusion.
- Froid : stimulation sensorielle fictive permettant de retrouver immédiatement sa lucidité.
- Foudre : stimulation nerveuse magique supprimant immédiatement la confusion, avec risque de paralysie en cas de puissance excessive.
- Interactions indépendantes de l’origine de la confusion ; traitement dédié universel et immédiat. Seuils et coefficients à simuler.
- Six afflictions sur treize validées pour leurs interactions thérapeutiques. Aucun changement moteur ni simulation.

### Silence — interactions thérapeutiques validées le 30 novembre 2026

- Vent : rétablissement magique immédiat de la capacité à produire des sons et à prononcer des incantations.
- Eau : purification magique neutralisant immédiatement le silence.
- Interactions indépendantes de l’origine du silence ; traitement dédié universel et immédiat. Aucune réparation automatique des lésions anatomiques ; les autres conditions d’incantation restent applicables. Seuils et coefficients à simuler.
- Sept afflictions sur treize validées pour leurs interactions thérapeutiques. Aucun changement moteur ni simulation.

### Corrosion — interactions thérapeutiques validées le 30 novembre 2026

- Eau : élimination immédiate de l’agent corrosif.
- Terre : absorption et neutralisation immédiates de l’agent corrosif.
- Froid : suspension immédiate et temporaire du processus de corrosion.
- Dans le système de jeu, ces interactions s’appliquent indépendamment de l’origine de la corrosion et du matériau touché. Aucune réparation automatique des équipements ou tissus déjà endommagés. Seuils et coefficients à simuler.
- Huit afflictions sur treize validées pour leurs interactions thérapeutiques. Aucun changement moteur ni simulation.

### Aveuglement — interactions thérapeutiques validées le 30 novembre 2026

- Eau : purification oculaire magique réduisant ou supprimant immédiatement l’aveuglement.
- Vent : dissipation magique des obstacles à la vision, permettant de retrouver immédiatement la vue dans la limite des fonctions anatomiques disponibles.
- Interactions indépendantes de l’origine de l’affliction ; traitement dédié universel et immédiat. Aucune régénération automatique des organes visuels détruits. Seuils et coefficients à simuler.
- Neuf afflictions sur treize validées pour leurs interactions thérapeutiques. Aucun changement moteur ni simulation.

### Fracture — interactions thérapeutiques validées le 30 novembre 2026

- Terre : attelle minérale stabilisant immédiatement la fracture tant que l’attelle reste intacte.
- Froid : réduction immédiate et temporaire de la douleur et des limitations associées, sans réparation de la fracture.
- Eau : régénération magique réparant immédiatement la fracture ; cette réparation explicite constitue une exception à l’absence de réparation automatique des lésions.
- Traitement dédié universel et immédiat, indépendamment de l’origine. Seuils et coefficients à simuler.
- Dix afflictions sur treize validées pour leurs interactions thérapeutiques. Aucun changement moteur ni simulation.


### Complément de traçabilité — validations explicites GEL-T, PAR-T, CONF-T et SIL-T du 30 novembre 2026

Les textes ci-dessous reproduisent les règles soumises puis explicitement validées dans la conversation de conception. Les divergences signalées restent ouvertes à réconciliation ; aucune suppression silencieuse des décisions antérieures.

#### Gel
- GEL-T01 : le feu réduit ou neutralise immédiatement le gel selon sa puissance.
- GEL-T02 : un excès de chaleur peut provoquer une brûlure.
- GEL-T03 : le vent chaud peut également traiter le gel.
- GEL-T04 : le froid, le vent froid et l'eau dans certaines conditions peuvent aggraver le gel.
- GEL-T05 : les lésions anatomiques persistent après neutralisation.
- GEL-T06 : les seuils de puissance seront déterminés pendant l'équilibrage numérique.

#### Paralysie
- PAR-T01 : la foudre et le feu (stimulation thermique) peuvent neutraliser la paralysie immédiatement si leur puissance est adaptée, conformément à l'arbitrage explicite du 30 novembre 2026.
- PAR-T02 : une puissance insuffisante peut réduire l'intensité de la paralysie.
- PAR-T03 : une puissance excessive peut aggraver la paralysie ou provoquer de nouvelles lésions.
- PAR-T04 : le froid peut aggraver la paralysie.
- PAR-T05 : les lésions anatomiques persistent après neutralisation.
- PAR-T06 : les seuils de puissance seront définis pendant l'équilibrage numérique.

#### Confusion
- CONF-T01 : l'eau, le froid et la foudre peuvent neutraliser la confusion.
- CONF-T02 : le traitement agit immédiatement si sa puissance est suffisante.
- CONF-T03 : une puissance insuffisante peut réduire l'intensité de la confusion.
- CONF-T04 : une puissance excessive peut provoquer une nouvelle affliction selon l'élément utilisé.
- CONF-T05 : les lésions anatomiques préexistantes persistent après le traitement.
- CONF-T06 : les seuils de puissance seront définis pendant l'équilibrage numérique.

#### Silence
- SIL-T01 : le vent et l'eau (purification magique) peuvent neutraliser le silence, conformément à l'arbitrage explicite du 30 novembre 2026.
- SIL-T02 : le traitement agit immédiatement si sa puissance est suffisante.
- SIL-T03 : une puissance insuffisante peut réduire l'intensité de l'affliction.
- SIL-T04 : une puissance excessive peut provoquer un déséquilibre ou des lésions.
- SIL-T05 : les lésions anatomiques préexistantes persistent après le traitement.
- SIL-T06 : le traitement ne restaure pas la capacité de parler si les organes nécessaires restent endommagés ou détruits.
- SIL-T07 : les seuils de puissance seront définis pendant l'équilibrage numérique.

#### Réserves de réconciliation
- Paralysie : le tableau accompagnant PAR-T indiquait aucun traitement direct par le feu, alors que le document antérieur prévoit une stimulation thermique. Arbitrage utilisateur requis avant implémentation de cette interaction.
- Silence : le tableau accompagnant SIL-T indiquait aucun traitement direct par l'eau, alors que le document antérieur prévoit une purification magique. Arbitrage utilisateur requis avant implémentation de cette interaction.
- Les décisions thérapeutiques antérieures concernant saignement, brûlure, poison, corrosion, aveuglement et fracture sont conservées sans modification. Leur présence documentaire ne constitue pas une nouvelle authentification des validations historiques.
- Les règles transversales d'immédiateté, d'indépendance de l'origine pour les traitements dédiés et de distinction entre neutralisation et réparation restent applicables.
- Périmètre documentaire : dix afflictions sur treize disposent de sections thérapeutiques ; trempage, déséquilibre et pétrification restent à détailler. Aucun changement Godot, simulation ou fusion dans cette intervention.


### Arbitrage explicite des réserves thérapeutiques — 30 novembre 2026

- L'utilisateur valide explicitement le maintien des deux traitements supplémentaires proposés : paralysie par la foudre et le feu ; silence par le vent et l'eau.
- Les réserves de réconciliation PAR-T et SIL-T ci-dessus sont levées pour ces deux interactions. Les mentions « aucun traitement direct » concernant respectivement le feu et l'eau sont remplacées dans ce seul périmètre. Les autres règles validées restent applicables.
- Validation originale : « Je valide et passe à la suite », en réponse à la proposition de maintien des deux traitements supplémentaires.
- Seuils et coefficients à simuler ; aucune validation technique ni fusion.


### Trempage — interactions thérapeutiques validées le 30 novembre 2026

- TRE-T01 : le feu, le vent et la terre peuvent neutraliser le trempage, respectivement par séchage thermique, séchage par le vent et absorption par une matière sèche compatible, sans changement d'état simulé.
- TRE-T02 : le traitement agit immédiatement si sa puissance est suffisante.
- TRE-T03 : une puissance insuffisante réduit l'intensité du trempage.
- TRE-T04 : une puissance excessive peut provoquer une autre affliction selon l'élément utilisé, notamment brûlure par le feu ou déséquilibre par le vent.
- TRE-T05 : le froid peut déclencher la transition de l'affliction trempage vers gel selon AUD-08 et EL-07, sans changement d'état de matière simulé.
- TRE-T06 : la foudre peut exploiter le trempage pour amplifier ses effets, notamment dégâts électriques et paralysie.
- TRE-T07 : une nouvelle exposition à l'eau peut aggraver le trempage.
- TRE-T08 : traiter le trempage ne neutralise pas l'immersion si le personnage demeure dans l'eau.
- TRE-T09 : les lésions préexistantes persistent.
- TRE-T10 : les seuils et coefficients seront déterminés pendant l'équilibrage numérique.
- Validation explicite : « Oui la suite ». Onze traitements sur treize documentés ; déséquilibre et pétrification restent à détailler. Aucun changement moteur, simulation ou fusion.


### Déséquilibre — interactions thérapeutiques validées le 30 novembre 2026

- DES-T01 : la terre peut neutraliser le déséquilibre terrestre en stabilisant les appuis.
- DES-T02 : le vent peut neutraliser le déséquilibre terrestre et aérien.
- DES-T03 : le traitement agit immédiatement si sa puissance est suffisante.
- DES-T04 : une puissance insuffisante réduit le degré de déséquilibre.
- DES-T05 : une puissance excessive du vent peut aggraver le déséquilibre ou provoquer un déplacement forcé.
- DES-T06 : l'eau et le froid peuvent aggraver le déséquilibre selon les conditions du terrain.
- DES-T07 : neutraliser le déséquilibre aérien peut permettre de reprendre le vol si les conditions anatomiques et environnementales le permettent.
- DES-T08 : les lésions et dégâts de chute déjà subis persistent.
- DES-T09 : les trois degrés de déséquilibre terrestre et les trois degrés de déséquilibre aérien précédemment validés sont conservés.
- DES-T10 : les seuils et coefficients seront déterminés pendant l'équilibrage numérique.
- Validation explicite : « Je valide, la suite ».

### Pétrification — interactions thérapeutiques validées le 30 novembre 2026

- PET-T01 : l'eau et la terre peuvent neutraliser la pétrification, respectivement par dissolution magique de la minéralisation et inversion magique du processus.
- PET-T02 : le traitement agit immédiatement si sa puissance est suffisante.
- PET-T03 : une puissance insuffisante réduit le degré de pétrification.
- PET-T04 : la terre peut provoquer ou neutraliser la pétrification selon la nature de la compétence utilisée.
- PET-T05 : les parties dépétrifiées retrouvent leurs fonctions anatomiques si elles sont intactes.
- PET-T06 : les fissures, fractures et destructions anatomiques survenues pendant la pétrification persistent après le traitement.
- PET-T07 : une exposition excessive au feu peut endommager les parties pétrifiées.
- PET-T08 : le traitement est indépendant de l'origine de la pétrification.
- PET-T09 : aucune modification des compétences acquises ni de leur maîtrise.
- PET-T10 : les seuils et coefficients seront déterminés pendant l'équilibrage numérique.
- Validation explicite : « Je valide et mets le doc maître à jour ».

### Bilan documentaire des traitements — 30 novembre 2026

- Treize afflictions sur treize disposent de décisions thérapeutiques documentées : saignement, brûlure, poison, gel, paralysie, confusion, silence, corrosion, aveuglement, fracture, trempage, déséquilibre, pétrification.
- Les règles transversales et arbitrages antérieurs restent applicables. Les bilans intermédiaires de couverture sont historiques.
- Restent à contrôler la cohérence des interactions (78 paires distinctes), les conditions de résolution, les seuils et coefficients, puis les simulations et tests. La couverture documentaire ne vaut pas validation technique. Aucun changement Godot, simulation ou fusion dans cette intervention.


### COM-BENCH V1 — matrice préliminaire des 78 paires (30 novembre 2026)

Statut : étude, non validée comme ensemble de nouvelles règles. C = lien conditionnel documenté ; A = interaction élémentaire associée, pas nécessairement interaction directe entre états ; P = proposition à arbitrer ; I = indépendance par défaut. Les catégories conceptuelles validées restent indépendance, synergie, aggravation, antagonisme, transformation. Les codes C/A/P/I décrivent le statut de l'examen, pas un remplacement de ces catégories. Examiner les deux directions et les conditions anatomiques, sources, immunités et ordre de résolution avant implémentation. AFF-01 à AFF-20 conservées. Aucun coefficient, simulation ou changement moteur.

| ID | Affliction A | Affliction B | Code | Observation |
|---|---|---|---|---|
| INT-01 | Saignement | Brûlure | A | Cautérisation par feu, risque de brûlure ; pas d'effet automatique de brûlure active. |
| INT-02 | Saignement | Poison | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-03 | Saignement | Gel | A | Froid ralentit ou suspend saignement ; gel actif seul à préciser. |
| INT-04 | Saignement | Paralysie | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-05 | Saignement | Confusion | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-06 | Saignement | Silence | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-07 | Saignement | Corrosion | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-08 | Saignement | Aveuglement | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-09 | Saignement | Fracture | P | Fracture ouverte pourrait provoquer saignement. |
| INT-10 | Saignement | Trempage | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-11 | Saignement | Déséquilibre | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-12 | Saignement | Pétrification | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-13 | Brûlure | Poison | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-14 | Brûlure | Gel | A | Antagonisme thermique conditionnel. |
| INT-15 | Brûlure | Paralysie | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-16 | Brûlure | Confusion | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-17 | Brûlure | Silence | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-18 | Brûlure | Corrosion | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-19 | Brûlure | Aveuglement | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-20 | Brûlure | Fracture | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-21 | Brûlure | Trempage | A | Feu sèche, eau éteint certaines brûlures ; pas d'automaticité. |
| INT-22 | Brûlure | Déséquilibre | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-23 | Brûlure | Pétrification | P | Feu excessif endommage parties pétrifiées ; effet brûlure active à arbitrer. |
| INT-24 | Poison | Gel | A | Froid ralentit poison ; gel actif à préciser. |
| INT-25 | Poison | Paralysie | C | Certains poisons déclenchent paralysie. |
| INT-26 | Poison | Confusion | C | Certains poisons déclenchent confusion. |
| INT-27 | Poison | Silence | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-28 | Poison | Corrosion | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-29 | Poison | Aveuglement | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-30 | Poison | Fracture | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-31 | Poison | Trempage | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-32 | Poison | Déséquilibre | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-33 | Poison | Pétrification | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-34 | Gel | Paralysie | A | Froid peut aggraver paralysie. |
| INT-35 | Gel | Confusion | A | Froid traite confusion ; gel actif non automatique. |
| INT-36 | Gel | Silence | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-37 | Gel | Corrosion | A | Froid suspend corrosion. |
| INT-38 | Gel | Aveuglement | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-39 | Gel | Fracture | A | Froid réduit temporairement limitations fracture. |
| INT-40 | Gel | Trempage | C | Trempage augmente vulnérabilité au froid ; transformation possible en gel. |
| INT-41 | Gel | Déséquilibre | P | Mobilité réduite ou glace pourrait favoriser déséquilibre. |
| INT-42 | Gel | Pétrification | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-43 | Paralysie | Confusion | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-44 | Paralysie | Silence | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-45 | Paralysie | Corrosion | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-46 | Paralysie | Aveuglement | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-47 | Paralysie | Fracture | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-48 | Paralysie | Trempage | C | Trempage peut amplifier effets foudre dont paralysie. |
| INT-49 | Paralysie | Déséquilibre | P | Paralysie motrice pourrait compromettre appuis ou vol. |
| INT-50 | Paralysie | Pétrification | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-51 | Confusion | Silence | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-52 | Confusion | Corrosion | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-53 | Confusion | Aveuglement | P | Limitations perceptives superposées ; éviter pénalités arbitraires. |
| INT-54 | Confusion | Fracture | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-55 | Confusion | Trempage | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-56 | Confusion | Déséquilibre | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-57 | Confusion | Pétrification | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-58 | Silence | Corrosion | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-59 | Silence | Aveuglement | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-60 | Silence | Fracture | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-61 | Silence | Trempage | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-62 | Silence | Déséquilibre | A | Vent excessif lors du traitement silence peut provoquer déséquilibre. |
| INT-63 | Silence | Pétrification | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-64 | Corrosion | Aveuglement | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-65 | Corrosion | Fracture | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-66 | Corrosion | Trempage | A | Eau neutralise corrosion ; trempage actif non automatiquement thérapeutique. |
| INT-67 | Corrosion | Déséquilibre | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-68 | Corrosion | Pétrification | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-69 | Aveuglement | Fracture | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-70 | Aveuglement | Trempage | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-71 | Aveuglement | Déséquilibre | P | Perte vision pourrait compromettre déplacements. |
| INT-72 | Aveuglement | Pétrification | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-73 | Fracture | Trempage | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-74 | Fracture | Déséquilibre | P | Fracture compromet appuis ; chute pourrait provoquer fracture. |
| INT-75 | Fracture | Pétrification | C | Fractures pendant pétrification persistent après traitement. |
| INT-76 | Trempage | Déséquilibre | P | Alourdissement ou terrain glissant pourrait favoriser déséquilibre. |
| INT-77 | Trempage | Pétrification | I | Indépendance par défaut, conséquences fonctionnelles conservées. |
| INT-78 | Déséquilibre | Pétrification | I | Indépendance par défaut, conséquences fonctionnelles conservées. |

Bilan de couverture : 78 paires uniques ; 5 liens conditionnels documentés, 11 interactions élémentaires associées, 8 propositions, 54 indépendances par défaut. Audit de cohérence approfondi et arbitrages encore requis. Ne pas confondre couverture et validation.


### COM-BENCH V1 — règles transversales d'interaction passive validées

- INT-R01 : deux afflictions peuvent coexister sans interagir.
- INT-R02 : une affliction ne produit pas automatiquement les propriétés de son élément d'origine.
- INT-R03 : une interaction directe entre deux afflictions nécessite une règle explicite.
- INT-R04 : les conséquences anatomiques et fonctionnelles peuvent se combiner sans modifier les compétences acquises.
- INT-R05 : aucune interaction ne contourne les résistances et immunités applicables.
- INT-R06 : aucune interaction ne peut engendrer une boucle infinie.
- Validation explicite : « Je valide ». Les 78 paires restent à auditer individuellement ; aucun changement moteur, simulation ou fusion.


### COM-BENCH V1 — audit lot 1/12 : saignement, validation explicite

- INT-SA01 : la corrosion peut provoquer un saignement lorsqu'elle occasionne une lésion anatomique compatible.
- INT-SA02 : une fracture ouverte peut provoquer un saignement.
- INT-SA03 : une chute consécutive à un déséquilibre peut provoquer un saignement selon les blessures occasionnées.
- INT-SA04 : ces trois interactions ne sont jamais systématiques. Elles dépendent des lésions, des résistances et de l'anatomie de la cible.
- INT-SA05 : les neuf autres paires restent indépendantes, sans supprimer les traitements élémentaires précédemment validés : brûlure, poison, gel, paralysie, confusion, silence, aveuglement, trempage, pétrification.
- Validation explicite : « Je valide ». Ces décisions prévalent sur les classifications préliminaires des paires INT-01 à INT-12. Couverture validée de cet audit : 12/78. Aucun changement moteur, simulation ou fusion.


### COM-BENCH V1 — audit lot 2/12 : brûlure, validation explicite

- INT-BR01 : la brûlure et le gel ne se neutralisent pas automatiquement. Leurs interactions thermiques nécessitent des conditions compatibles.
- INT-BR02 : une brûlure peut provoquer une paralysie si elle endommage les fonctions nerveuses ou musculaires.
- INT-BR03 : une brûlure peut provoquer un silence si elle affecte les organes nécessaires à la parole.
- INT-BR04 : une brûlure peut provoquer un aveuglement si elle endommage les fonctions visuelles.
- INT-BR05 : le trempage ne neutralise pas automatiquement une brûlure. Une application d'eau compatible peut néanmoins éteindre une brûlure thermique active.
- INT-BR06 : une brûlure active ne fissure pas automatiquement les parties pétrifiées. Une exposition excessive au feu peut en revanche les endommager.
- INT-BR07 : les cinq autres paires restent indépendantes : poison, confusion, corrosion, fracture et déséquilibre.
- INT-BR08 : toutes ces interactions respectent les conditions anatomiques, les résistances et les immunités de la cible.
- Validation explicite : « Oui ». Ces décisions prévalent sur les classifications préliminaires INT-13 à INT-23. Couverture validée : 23/78. Aucun changement moteur, simulation ou fusion.


### COM-BENCH V1 — audit lot 3/12 : poison, validation explicite

- INT-PO01 : le gel ne neutralise pas automatiquement le poison. Une application de froid adaptée peut ralentir temporairement sa propagation.
- INT-PO02 : certains poisons peuvent provoquer une paralysie.
- INT-PO03 : certains poisons peuvent provoquer une confusion.
- INT-PO04 : certains poisons peuvent provoquer un silence.
- INT-PO05 : certains poisons peuvent provoquer un aveuglement.
- INT-PO06 : certains poisons peuvent provoquer un déséquilibre terrestre ou aérien.
- INT-PO07 : neutraliser le poison ne supprime pas automatiquement les afflictions secondaires déjà déclenchées.
- INT-PO08 : tous les traitements antipoison validés restent universels, indépendamment des effets du poison.
- INT-PO09 : les interactions respectent les résistances, les immunités et les propriétés anatomiques de la cible.
- INT-PO10 : les cinq autres paires restent indépendantes : gel (hors traitement élémentaire PO01), corrosion, fracture, trempage et pétrification.
- Validation explicite : « Je valide ». Ces décisions prévalent sur les classifications préliminaires INT-24 à INT-33. Couverture validée : 33/78. Aucun changement moteur, simulation ou fusion.


### COM-BENCH V1 — audit lot 4/12 : gel, validation explicite

- INT-GE01 : le gel peut provoquer ou aggraver une paralysie lorsque les fonctions nerveuses ou musculaires sont affectées.
- INT-GE02 : le gel ne neutralise pas automatiquement la confusion.
- INT-GE03 : le gel peut provoquer un silence si les organes nécessaires à la parole sont affectés.
- INT-GE04 : le gel ne suspend pas automatiquement la corrosion.
- INT-GE05 : le gel peut provoquer un aveuglement si les fonctions visuelles sont affectées.
- INT-GE06 : le gel ne soigne ni ne stabilise automatiquement une fracture.
- INT-GE07 : le trempage augmente la vulnérabilité au froid ; au seuil prévu, le gel remplace l'affliction trempage concernée selon AUD-08 et EL-07, sans changement d'état de matière simulé.
- INT-GE08 : le gel peut provoquer ou aggraver un déséquilibre terrestre ou aérien.
- INT-GE09 : le gel et la pétrification restent indépendants. Leurs limitations fonctionnelles peuvent coexister sans pénalité artificiellement doublée.
- INT-GE10 : neutraliser le gel ne supprime pas automatiquement les afflictions secondaires ni les lésions occasionnées.
- INT-GE11 : toutes ces interactions respectent les résistances, les immunités et les propriétés anatomiques de la cible.
- Les traitements élémentaires précédemment validés restent intégralement applicables.
- Validation explicite : « Oui ». Ces décisions prévalent sur les classifications préliminaires INT-34 à INT-42. Couverture validée : 42/78. Aucun changement moteur, simulation ou fusion.


### COM-BENCH V1 — audit lot 5/12 : paralysie, validation explicite

- INT-PA01 : la paralysie et la confusion restent indépendantes.
- INT-PA02 : la paralysie peut provoquer un silence si elle affecte les fonctions nécessaires à la parole.
- INT-PA03 : la paralysie et la corrosion restent indépendantes.
- INT-PA04 : la paralysie peut provoquer un aveuglement si elle affecte les fonctions nécessaires à la vision.
- INT-PA05 : la paralysie ne provoque pas directement de fracture. Une chute consécutive à la paralysie peut néanmoins occasionner une fracture.
- INT-PA06 : le trempage peut amplifier les effets de la foudre et ainsi provoquer ou aggraver une paralysie. Le trempage seul ne provoque pas de paralysie.
- INT-PA07 : la paralysie peut provoquer ou aggraver un déséquilibre terrestre ou aérien.
- INT-PA08 : la paralysie et la pétrification restent indépendantes, sans doublement artificiel des limitations fonctionnelles.
- INT-PA09 : neutraliser la paralysie ne supprime pas automatiquement les afflictions secondaires ni les lésions occasionnées.
- INT-PA10 : toutes ces interactions respectent les résistances, les immunités et les propriétés anatomiques de la cible.
- Validation explicite : « Oui ». Ces décisions prévalent sur les classifications préliminaires INT-43 à INT-50. Couverture validée : 50/78. Aucun changement moteur, simulation ou fusion.


### COM-BENCH V1 — audit lot 6/12 : confusion, validation explicite

- INT-CO01 : la confusion et le silence restent indépendants.
- INT-CO02 : la confusion et la corrosion restent indépendantes.
- INT-CO03 : la confusion et l'aveuglement peuvent combiner leurs perturbations perceptives et augmenter les difficultés de ciblage.
- INT-CO04 : la confusion et la fracture restent indépendantes.
- INT-CO05 : le trempage ne neutralise pas automatiquement la confusion. Une purification magique par l'eau reste un traitement compatible.
- INT-CO06 : la confusion peut provoquer ou aggraver un déséquilibre terrestre ou aérien si elle perturbe suffisamment l'orientation spatiale.
- INT-CO07 : la confusion et la pétrification restent indépendantes.
- INT-CO08 : aucune combinaison ne modifie directement les compétences acquises ni leur maîtrise.
- INT-CO09 : les perturbations affectant une même fonction ne doivent pas entraîner de pénalités artificiellement multipliées.
- INT-CO10 : neutraliser la confusion ne supprime pas automatiquement les afflictions secondaires déjà déclenchées.
- INT-CO11 : toutes ces interactions respectent les résistances, les immunités et les propriétés anatomiques de la cible.
- Validation explicite : « Je valide ». Ces décisions prévalent sur les classifications préliminaires INT-51 à INT-57. Couverture validée : 57/78. Aucun changement moteur, simulation ou fusion.


### COM-BENCH V1 — audit lot 7/12 : silence, validation explicite

- INT-SI01 : la corrosion peut provoquer un silence si elle endommage les fonctions anatomiques nécessaires à la parole.
- INT-SI02 : le silence et l'aveuglement restent indépendants.
- INT-SI03 : une fracture peut provoquer un silence si elle empêche le fonctionnement des organes nécessaires à la parole.
- INT-SI04 : le trempage ne neutralise pas automatiquement le silence.
- INT-SI05 : le silence et le déséquilibre restent indépendants. Une puissance excessive du vent utilisé comme traitement peut néanmoins provoquer un déséquilibre.
- INT-SI06 : la pétrification peut provoquer un silence lorsqu'elle affecte les organes nécessaires à la parole.
- INT-SI07 : neutraliser le silence ne restaure pas automatiquement les fonctions anatomiques endommagées, immobilisées ou détruites.
- INT-SI08 : les sorts ne nécessitant aucune incantation vocale restent utilisables si leurs autres conditions sont réunies.
- INT-SI09 : les traitements par l'eau et le vent précédemment validés restent applicables.
- INT-SI10 : toutes ces interactions respectent les résistances, les immunités et les propriétés anatomiques de la cible.
- Validation explicite : « Je valide ». Ces décisions prévalent sur les classifications préliminaires INT-58 à INT-63. Couverture validée : 63/78. Aucun changement moteur, simulation ou fusion.


### COM-BENCH V1 — audit lot 8/12 : corrosion, validation explicite

- INT-CR01 : la corrosion peut provoquer un aveuglement si elle endommage les fonctions visuelles.
- INT-CR02 : la corrosion peut fragiliser les os ou les structures anatomiques équivalentes et provoquer une fracture si les contraintes mécaniques dépassent leur résistance restante.
- INT-CR03 : le trempage ne neutralise pas automatiquement la corrosion.
- INT-CR04 : la corrosion peut provoquer ou aggraver un déséquilibre terrestre ou aérien si elle affecte les fonctions correspondantes.
- INT-CR05 : la corrosion peut endommager les parties pétrifiées si leur composition minérale est vulnérable.
- INT-CR06 : la destruction d'une partie pétrifiée par corrosion ne constitue pas un traitement de la pétrification.
- INT-CR07 : neutraliser la corrosion ne restaure pas les tissus, les structures anatomiques ou les équipements déjà endommagés.
- INT-CR08 : les traitements par l'eau, la terre et le froid précédemment validés restent applicables.
- INT-CR09 : toutes ces interactions respectent les résistances, les immunités et les propriétés anatomiques et matérielles de la cible.
- Validation explicite : « Je valide ». Ces décisions prévalent sur les classifications préliminaires INT-64 à INT-68. Couverture validée : 68/78. Aucun changement moteur, simulation ou fusion.


### COM-BENCH V1 — audit lot 9/12 : aveuglement, validation explicite

- INT-AV01 : une fracture peut provoquer un aveuglement si elle endommage les structures anatomiques nécessaires à la vision.
- INT-AV02 : le trempage ne neutralise pas automatiquement l'aveuglement.
- INT-AV03 : l'aveuglement peut provoquer ou aggraver un déséquilibre terrestre ou aérien lorsque la cible dépend de sa vision pour s'orienter.
- INT-AV04 : les créatures disposant de capacités perceptives alternatives peuvent compenser partiellement ou totalement leur aveuglement, selon leurs caractéristiques.
- INT-AV05 : la pétrification peut provoquer un aveuglement lorsqu'elle affecte les fonctions visuelles.
- INT-AV06 : neutraliser l'aveuglement ne régénère pas automatiquement les organes visuels endommagés ou détruits.
- INT-AV07 : les traitements par l'eau et le vent précédemment validés restent applicables.
- INT-AV08 : l'aveuglement ne modifie pas directement les compétences acquises ni leur maîtrise, mais peut empêcher leur utilisation normale.
- INT-AV09 : toutes ces interactions respectent les résistances, les immunités et les propriétés anatomiques de la cible.
- Validation explicite : « Je valide ». Ces décisions prévalent sur les classifications préliminaires INT-69 à INT-72. Couverture validée : 72/78. Aucun changement moteur, simulation ou fusion.


### COM-BENCH V1 — audit lot 10/12 : fracture, validation explicite

- INT-FR01 : le trempage ne soigne pas automatiquement une fracture.
- INT-FR02 : la régénération magique par l'eau peut réparer une fracture, conformément aux règles précédemment validées.
- INT-FR03 : une fracture peut provoquer ou aggraver un déséquilibre terrestre ou aérien selon sa localisation et sa gravité.
- INT-FR04 : une chute provoquée par un déséquilibre peut occasionner une fracture selon les conditions de l'impact.
- INT-FR05 : la pétrification ne répare pas une fracture préexistante.
- INT-FR06 : une partie pétrifiée peut se fracturer si les contraintes mécaniques dépassent sa résistance structurelle.
- INT-FR07 : neutraliser la pétrification ne répare pas automatiquement les fractures occasionnées pendant celle-ci.
- INT-FR08 : l'immobilisation par la terre, le soulagement temporaire par le froid et la régénération magique par l'eau restent applicables.
- INT-FR09 : les interactions entre fracture et déséquilibre ne doivent jamais engendrer de boucle infinie.
- INT-FR10 : toutes ces interactions respectent les résistances, les immunités et les propriétés anatomiques et matérielles de la cible.
- Validation explicite : « Je valide ». Ces décisions prévalent sur les classifications préliminaires INT-73 à INT-75. Couverture validée : 75/78. Aucun changement moteur, simulation ou fusion.


### COM-BENCH V1 — audit lot 11/12 : trempage, validation explicite

- INT-TR01 : le trempage peut provoquer ou aggraver un déséquilibre terrestre lorsque l'adhérence ou la répartition du poids est suffisamment perturbée.
- INT-TR02 : le trempage peut provoquer ou aggraver un déséquilibre aérien lorsque l'eau compromet les capacités de vol.
- INT-TR03 : les conséquences du trempage dépendent de l'anatomie, des équipements et des matériaux de la cible.
- INT-TR04 : le trempage ne neutralise pas automatiquement la pétrification.
- INT-TR05 : le trempage et la pétrification peuvent coexister.
- INT-TR06 : les traitements de la pétrification par l'eau et la terre restent applicables.
- INT-TR07 : neutraliser le trempage ne supprime pas automatiquement les afflictions secondaires ni les lésions occasionnées.
- INT-TR08 : toutes ces interactions respectent les résistances, les immunités et les propriétés anatomiques et matérielles de la cible.
- Validation explicite : « Je valide ». Ces décisions prévalent sur les classifications préliminaires INT-76 à INT-77. Couverture validée : 77/78. Aucun changement moteur, simulation ou fusion.


### COM-BENCH V1 — audit lot 12/12 : déséquilibre, validation explicite

- INT-DE01 : la pétrification peut provoquer ou aggraver un déséquilibre terrestre lorsqu'elle compromet les appuis ou la répartition du poids.
- INT-DE02 : la pétrification peut provoquer ou aggraver un déséquilibre aérien lorsqu'elle compromet les capacités de vol.
- INT-DE03 : une chute peut fissurer, fracturer ou détruire une partie pétrifiée selon les conditions de l'impact.
- INT-DE04 : le déséquilibre ne provoque pas directement de pétrification.
- INT-DE05 : une chute ne constitue jamais un traitement de la pétrification.
- INT-DE06 : neutraliser la pétrification ne rétablit pas automatiquement l'équilibre de la cible.
- INT-DE07 : neutraliser le déséquilibre ne répare pas les lésions occasionnées par une chute.
- INT-DE08 : les traitements du déséquilibre par la terre et le vent restent applicables.
- INT-DE09 : les interactions entre pétrification, déséquilibre, chute et fracture ne doivent jamais engendrer de boucle infinie.
- INT-DE10 : toutes ces interactions respectent les résistances, les immunités et les propriétés anatomiques et matérielles de la cible.
- Validation explicite : « Je valide et passe à l’audit transversale ». Ces décisions prévalent sur la classification préliminaire INT-78. Couverture validée : 78/78. Aucun changement moteur, simulation ou fusion.


### COM-BENCH V1 — audit transversal, cycle 1

Statut : constats documentaires et risques à arbitrer, aucune nouvelle règle validée. Relecture des 78 entrées préliminaires, des douze lots validés, de INT-R01 à INT-R06 et AFF-01 à AFF-20. Couverture conceptuelle 78/78 ; validation technique non effectuée.

- AUD-01 : cycles fracture/déséquilibre/chute ; mécanisme de terminaison à spécifier (AFF-16, INT-FR09, INT-DE09).
- AUD-02 : éviter les pénalités multiples d'une même limitation fonctionnelle (INT-R04, INT-GE09, INT-PA08, INT-CO09).
- AUD-03 : distinguer affliction secondaire autonome, effet dépendant d'une source encore active et lésion persistante (INT-PO07, INT-GE10, AFF-14).
- AUD-04 : préciser la portée des immunités face aux conséquences physiques et anatomiques (AFF-07, AFF-08, AFF-10, INT-R05), sans contourner une immunité validée.
- AUD-05 : ordre déterministe des effets et traitements simultanés (AFF-11, AFF-14).
- AUD-06 : vérifier le contrôle permanent par alternance d'afflictions malgré leurs plafonds individuels (AFF-06, AFF-12).
- AUD-07 : matrice préliminaire non consolidée ; les lots validés prévalent, mais une matrice normative unique reste à produire et vérifier.
- AUD-08 : préciser la consommation du trempage lors de sa transformation en gel et la persistance de l'immersion (INT-GE07).

Priorité proposée : AUD-01, AUD-02 et AUD-03, puis ordre de résolution, immunités, contrôle, transformation et consolidation documentaire. Aucun coefficient fixé, aucune simulation, modification Godot ou fusion. Les constats ne constituent pas une validation des solutions.


### COM-BENCH V1 — AUD-01 : garanties validées

- AUD-01-R01 : chaque événement de combat possède un identifiant unique.
- AUD-01-R02 : chaque conséquence secondaire conserve la référence de son événement d'origine.
- AUD-01-R03 : une même interaction ne peut pas se déclencher indéfiniment à partir du même événement et du même état anatomique.
- AUD-01-R04 : une nouvelle action ou une nouvelle modification réelle de l'état de la cible peut déclencher une nouvelle interaction.
- AUD-01-R05 : le moteur dispose d'une limite de sécurité supplémentaire pour interrompre toute propagation anormale et enregistrer l'anomalie.
- Validation explicite : « Je valide et corrigeons les risques et incohérence trouvés ». Garanties validées en conception ; terminaison effective, seuil de sécurité et tests non démontrés. Aucun changement moteur ni fusion.


### COM-BENCH V1 — corrections transversales validées, cycle 2

Validation explicite : « je valise » en réponse à la validation commune AUD-02 à AUD-08. AUD-06 reste expérimental.

- AUD-02 : évaluer les limitations par fonction ; aucune neutralisation supplémentaire d'une fonction déjà indisponible ; dommages physiques et limitations de fonctions distinctes cumulables selon leurs règles.
- AUD-03 : distinguer effet dépendant d'une cause active, affliction autonome et lésion ; disparition du premier si aucune cause ne le maintient, persistance des autres selon leurs règles ; traitements réussis immédiats.
- AUD-04 : distinguer immunités aux dégâts, afflictions et déclencheurs ; incapacité anatomique possible sans attribuer une affliction interdite ; aucun contournement d'immunité.
- AUD-05 : ordre proposé validé en conception : identification action/sources, protections/résistances, calcul dégâts et traitements, effets directs, conséquences anatomiques, interactions secondaires, fonctions, survie/fin de combat, enregistrement. INIT et FIN restent applicables. Priorités intra-phase et tests restent ouverts.
- AUD-06 : comparer résistance progressive, rendement décroissant et protection temporaire ; aucun mécanisme définitif sélectionné ; préserver les incapacités anatomiques réelles.
- AUD-07 : matrice consolidée ci-dessous remplace la matrice préliminaire comme index normatif des paires ; les règles détaillées validées et traitements associés restent applicables. Les références CT sont des identifiants de scénarios à préparer, non des tests exécutés.
- AUD-08 : froid insuffisant maintient trempage ; seuil atteint permet la transition de l'affliction trempage vers gel, sans simulation de changement d'état de la matière ; immersion maintenue si la cible demeure dans l'eau ; retour du trempage uniquement selon exposition ou eau disponible ; aucune boucle.

#### Matrice consolidée des 78 paires

Conditions communes : chaque interaction conditionnelle respecte anatomie, matériaux, sources, intensité, résistances et immunités ; aucune automaticité non prévue ; INT-R01 à R06, AFF-01 à AFF-20, traitements validés et règles transversales ci-dessus applicables. Les flèches indiquent le sens causal possible, non une garantie de déclenchement. Les règles référencées précisent les conditions et traitements ; les seuils restent ouverts.

| ID | Affliction A | Affliction B | Interaction consolidée | Références | Scénario prévu |
|---|---|---|---|---|---|
| INT-01 | Saignement | Brûlure | Indépendance ; cautérisation par feu | INT-SA05, INT-R02 | CT-01 |
| INT-02 | Saignement | Poison | Indépendance | INT-SA05 | CT-02 |
| INT-03 | Saignement | Gel | Indépendance ; froid suspend | INT-SA05, INT-R02 | CT-03 |
| INT-04 | Saignement | Paralysie | Indépendance | INT-SA05 | CT-04 |
| INT-05 | Saignement | Confusion | Indépendance | INT-SA05 | CT-05 |
| INT-06 | Saignement | Silence | Indépendance | INT-SA05 | CT-06 |
| INT-07 | Saignement | Corrosion | Corrosion → saignement si lésion | INT-SA01 | CT-07 |
| INT-08 | Saignement | Aveuglement | Indépendance | INT-SA05 | CT-08 |
| INT-09 | Saignement | Fracture | Fracture ouverte → saignement | INT-SA02 | CT-09 |
| INT-10 | Saignement | Trempage | Indépendance | INT-SA05 | CT-10 |
| INT-11 | Saignement | Déséquilibre | Déséquilibre → chute → saignement | INT-SA03 | CT-11 |
| INT-12 | Saignement | Pétrification | Indépendance | INT-SA05 | CT-12 |
| INT-13 | Brûlure | Poison | Indépendance | INT-BR07 | CT-13 |
| INT-14 | Brûlure | Gel | Aucune neutralisation automatique ; interaction thermique sous conditions compatibles | INT-BR01 | CT-14 |
| INT-15 | Brûlure | Paralysie | Brûlure → paralysie anatomique | INT-BR02, AUD-04, AEL-06 | CT-15 |
| INT-16 | Brûlure | Confusion | Indépendance | INT-BR07 | CT-16 |
| INT-17 | Brûlure | Silence | Brûlure → silence anatomique | INT-BR03, AUD-04, AEL-06 | CT-17 |
| INT-18 | Brûlure | Corrosion | Indépendance ; lésions cumulables | INT-BR07 | CT-18 |
| INT-19 | Brûlure | Aveuglement | Brûlure → aveuglement anatomique | INT-BR04, AUD-04, AEL-06 | CT-19 |
| INT-20 | Brûlure | Fracture | Indépendance | INT-BR07 | CT-20 |
| INT-21 | Brûlure | Trempage | Indépendance ; eau compatible éteint | INT-BR05, INT-R02 | CT-21 |
| INT-22 | Brûlure | Déséquilibre | Indépendance | INT-BR07 | CT-22 |
| INT-23 | Brûlure | Pétrification | Indépendance ; feu excessif endommage minéral | INT-BR06 | CT-23 |
| INT-24 | Poison | Gel | Indépendance ; froid ralentit poison | INT-PO01, INT-PO10 | CT-24 |
| INT-25 | Poison | Paralysie | Poison → paralysie | INT-PO02 | CT-25 |
| INT-26 | Poison | Confusion | Poison → confusion | INT-PO03 | CT-26 |
| INT-27 | Poison | Silence | Poison → silence | INT-PO04 | CT-27 |
| INT-28 | Poison | Corrosion | Indépendance | INT-PO10 | CT-28 |
| INT-29 | Poison | Aveuglement | Poison → aveuglement | INT-PO05 | CT-29 |
| INT-30 | Poison | Fracture | Indépendance | INT-PO10 | CT-30 |
| INT-31 | Poison | Trempage | Indépendance | INT-PO10 | CT-31 |
| INT-32 | Poison | Déséquilibre | Poison → déséquilibre | INT-PO06 | CT-32 |
| INT-33 | Poison | Pétrification | Indépendance | INT-PO10 | CT-33 |
| INT-34 | Gel | Paralysie | Gel → paralysie | INT-GE01, AUD-04, AEL-06 | CT-34 |
| INT-35 | Gel | Confusion | Indépendance ; froid thérapeutique | INT-GE02, CONF-T01, INT-R02 | CT-35 |
| INT-36 | Gel | Silence | Gel → silence | INT-GE03, AUD-04, AEL-06 | CT-36 |
| INT-37 | Gel | Corrosion | Indépendance ; froid suspend corrosion | INT-GE04, INT-CR08, INT-R02 | CT-37 |
| INT-38 | Gel | Aveuglement | Gel → aveuglement | INT-GE05, AUD-04, AEL-06 | CT-38 |
| INT-39 | Gel | Fracture | Indépendance ; froid soulage | INT-GE06, INT-FR08, INT-R02 | CT-39 |
| INT-40 | Gel | Trempage | Trempage augmente la vulnérabilité au froid ; transition d'affliction au seuil, sans changement d'état de matière simulé | INT-GE07, AUD-08, OPT-03-R06, EL-07 | CT-40 |
| INT-41 | Gel | Déséquilibre | Gel → déséquilibre | INT-GE08 | CT-41 |
| INT-42 | Gel | Pétrification | Indépendance | INT-GE09 | CT-42 |
| INT-43 | Paralysie | Confusion | Indépendance | INT-PA01 | CT-43 |
| INT-44 | Paralysie | Silence | Paralysie → silence | INT-PA02, AUD-04, AEL-06 | CT-44 |
| INT-45 | Paralysie | Corrosion | Indépendance | INT-PA03 | CT-45 |
| INT-46 | Paralysie | Aveuglement | Paralysie → aveuglement | INT-PA04, AUD-04, AEL-06 | CT-46 |
| INT-47 | Paralysie | Fracture | Paralysie → chute → fracture | INT-PA05 | CT-47 |
| INT-48 | Paralysie | Trempage | Trempage + foudre → paralysie | INT-PA06 | CT-48 |
| INT-49 | Paralysie | Déséquilibre | Paralysie → déséquilibre | INT-PA07 | CT-49 |
| INT-50 | Paralysie | Pétrification | Indépendance | INT-PA08 | CT-50 |
| INT-51 | Confusion | Silence | Indépendance | INT-CO01 | CT-51 |
| INT-52 | Confusion | Corrosion | Indépendance | INT-CO02 | CT-52 |
| INT-53 | Confusion | Aveuglement | Synergie perceptive conditionnelle | INT-CO03 | CT-53 |
| INT-54 | Confusion | Fracture | Indépendance | INT-CO04 | CT-54 |
| INT-55 | Confusion | Trempage | Indépendance ; eau magique traite | INT-CO05 | CT-55 |
| INT-56 | Confusion | Déséquilibre | Confusion → déséquilibre | INT-CO06 | CT-56 |
| INT-57 | Confusion | Pétrification | Indépendance | INT-CO07 | CT-57 |
| INT-58 | Silence | Corrosion | Corrosion → silence | INT-SI01, AUD-04, AEL-06 | CT-58 |
| INT-59 | Silence | Aveuglement | Indépendance | INT-SI02 | CT-59 |
| INT-60 | Silence | Fracture | Fracture → silence | INT-SI03, AUD-04, AEL-06 | CT-60 |
| INT-61 | Silence | Trempage | Indépendance ; eau traite | INT-SI04, INT-SI09, INT-R02 | CT-61 |
| INT-62 | Silence | Déséquilibre | Indépendance ; vent excessif → déséquilibre | INT-SI05 | CT-62 |
| INT-63 | Silence | Pétrification | Pétrification → silence | INT-SI06, AUD-04, AEL-06 | CT-63 |
| INT-64 | Corrosion | Aveuglement | Corrosion → aveuglement | INT-CR01, AUD-04, AEL-06 | CT-64 |
| INT-65 | Corrosion | Fracture | Corrosion → fragilisation → fracture | INT-CR02 | CT-65 |
| INT-66 | Corrosion | Trempage | Indépendance ; eau traite | INT-CR03, INT-CR08, INT-R02 | CT-66 |
| INT-67 | Corrosion | Déséquilibre | Corrosion → déséquilibre | INT-CR04 | CT-67 |
| INT-68 | Corrosion | Pétrification | Corrosion → dommage minéral compatible | INT-CR05, INT-CR06 | CT-68 |
| INT-69 | Aveuglement | Fracture | Fracture → aveuglement | INT-AV01, AUD-04, AEL-06 | CT-69 |
| INT-70 | Aveuglement | Trempage | Indépendance ; eau traite | INT-AV02, INT-AV07, INT-R02 | CT-70 |
| INT-71 | Aveuglement | Déséquilibre | Aveuglement → déséquilibre si orientation visuelle nécessaire ; compensation perceptive possible | INT-AV03, INT-AV04 | CT-71 |
| INT-72 | Aveuglement | Pétrification | Pétrification → aveuglement | INT-AV05, AUD-04, AEL-06 | CT-72 |
| INT-73 | Fracture | Trempage | Indépendance ; eau magique répare | INT-FR01, INT-FR02 | CT-73 |
| INT-74 | Fracture | Déséquilibre | Fracture ↔ déséquilibre via chute | INT-FR03, INT-FR04, INT-FR09, AUD-01, AEL-07 | CT-74 |
| INT-75 | Fracture | Pétrification | Coexistence ; contraintes mécaniques dépassant la résistance → fracture minérale ; aucune réparation automatique | INT-FR05, INT-FR06, INT-FR07 | CT-75 |
| INT-76 | Trempage | Déséquilibre | Trempage → déséquilibre | INT-TR01, INT-TR02, INT-TR03 | CT-76 |
| INT-77 | Trempage | Pétrification | Indépendance | INT-TR04, INT-TR05, INT-TR06 | CT-77 |
| INT-78 | Déséquilibre | Pétrification | Pétrification → déséquilibre → chute → dommage minéral ; neutralisation sans restauration automatique de l'équilibre ni réparation des lésions | INT-DE01, INT-DE02, INT-DE03, INT-DE04, INT-DE05, INT-DE06, INT-DE07, INT-DE09, AUD-01, AEL-07 | CT-78 |

#### Contrôle documentaire cycle 2

Contrôles structurels exécutés : 78 lignes, 78 identifiants uniques, 78 paires non ordonnées uniques, références de règles présentes dans le document. Vérification de fidélité sémantique indépendante et tests runtime non réalisés. AUD-01 à AUD-05 et AUD-08 : orientations validées, preuves techniques restantes ; AUD-06 : choix ouvert ; AUD-07 : consolidation produite, contrôle final de fidélité restant. Aucun coefficient fixé, aucune modification Godot, simulation ou fusion.


### COM-BENCH V1 — étude comparative et corrections FID

Synthèse de l'étude comparative précédente, sans nouvelle vérification externe lors de cette sauvegarde. Références communautaires et expérimentales à revalider avant choix définitif ; aucun accès au code source ni test direct des jeux.

- Baldur's Gate 3 : groupes de compatibilité, priorités et moments de résolution.
- Divinity: Original Sin 2 : protections et interactions élémentaires explicites.
- Genshin Impact : quantités élémentaires, consommation et transformations partielles (modèle communautaire KQM).
- Elden Ring : accumulation et seuils spécifiques.
- Darkest Dungeon 1 : résistance temporaire aux contrôles et instances de dégâts persistants.
- Darkest Dungeon 2 : lisibilité et résolution des dégâts persistants par tour.
- Monster Hunter: World : seuils de tolérance croissants.
- Guild Wars 2 : modes de cumul et barre de défiance.
- Pokémon : distinction états persistants et temporaires.
- Path of Exile : modes de cumul différenciés, conservation des instances.

OPT-01 seuils spécifiques ; OPT-02 cumuls différenciés ; OPT-03 quantités élémentaires consommables ; OPT-04 tolérance croissante ; OPT-05 compatibilité et priorités ; OPT-06 moments de résolution ; OPT-07 prévisualisation ; OPT-08 journal causal. Toutes restent candidates, à examiner individuellement. Aucun changement des six éléments, treize afflictions, traitements immédiats, anatomie, persistance, initiative ou symétrie héros/ennemis.

FID-01 à FID-06 : corrections éditoriales appliquées à BR07 et INT-14/40/71/75/78, sans nouvelle mécanique. BR07 : confusion rétablie conformément à INT-16 et à l'indépendance par défaut INT-R01/R03 ; pétrification reste traitée par BR06. Contrôle de relecture et unicité des 78 paires prévu après écriture. Aucun test runtime, coefficient, changement Godot ou fusion.


### COM-BENCH V1 — OPT-01 validé

Option D (modèle hybride) et dix règles approuvées par « go » en réponse à la proposition explicite.

- OPT-01-R01 : chaque affliction possède ses propres conditions de déclenchement.
- OPT-01-R02 : une application suffisamment puissante peut déclencher immédiatement une affliction compatible.
- OPT-01-R03 : plusieurs applications peuvent progressivement atteindre un seuil.
- OPT-01-R04 : les seuils dépendent de la cible, de ses protections, de ses résistances et de son anatomie.
- OPT-01-R05 : aucune accumulation ne contourne une immunité.
- OPT-01-R06 : les accumulations peuvent diminuer naturellement selon la nature de l'affliction.
- OPT-01-R07 : les accumulations peuvent être localisées ou globales.
- OPT-01-R08 : l'accumulation préalable et l'intensité de l'affliction active sont deux données distinctes.
- OPT-01-R09 : les traitements réussis conservent leur efficacité immédiate.
- OPT-01-R10 : les seuils, vitesses d'accumulation et vitesses de diminution seront déterminés par simulation.

Les treize afflictions peuvent admettre un déclenchement immédiat et une accumulation compatible avec leur nature ; aucune jauge universelle imposée. Les modes précis de cumul restent à arbitrer dans OPT-02. Aucun coefficient, test runtime, changement Godot ou fusion.


### COM-BENCH V1 — OPT-02 validé en conception

Accord « go » en réponse à la proposition de validation des six modes, de leur répartition et des seize règles. Modes : instances indépendantes, addition des intensités, addition des durées, effet dominant, renouvellement, cumul anatomique.

| Affliction | Principal | Complémentaire |
|---|---|---|
| Saignement | Instances indépendantes | Localisation anatomique |
| Brûlure | Intensité | Localisation anatomique |
| Poison | Intensité plafonnée | Instances indépendantes |
| Gel | Intensité | Extension anatomique |
| Paralysie | Effet dominant par fonction | Durée plafonnée |
| Confusion | Intensité plafonnée | Durée plafonnée |
| Silence | Effet dominant par fonction | Durée plafonnée |
| Corrosion | Intensité | Dégradation anatomique ou matérielle |
| Aveuglement | Localisation anatomique | Capacité visuelle restante |
| Fracture | Dégradation anatomique | Aggravation des lésions |
| Trempage | Saturation plafonnée | Durée et exposition |
| Déséquilibre | Intensité | Effet dominant par fonction |
| Pétrification | Extension anatomique | Intensité |

- OPT-02-R01 : Chaque affliction possède ses propres modes de cumul.
- OPT-02-R02 : Plusieurs modes peuvent être combinés pour une même affliction.
- OPT-02-R03 : Intensité, durée, accumulation préalable et localisation restent distinctes.
- OPT-02-R04 : Chaque source d'application reste identifiable.
- OPT-02-R05 : Les instances indépendantes peuvent expirer séparément.
- OPT-02-R06 : Les cumuls d'intensité respectent des plafonds spécifiques.
- OPT-02-R07 : Les cumuls de durée respectent des plafonds spécifiques.
- OPT-02-R08 : Le renouvellement d'une affliction n'est jamais systématique.
- OPT-02-R09 : Les afflictions dominantes peuvent masquer des effets plus faibles sans nécessairement les supprimer.
- OPT-02-R10 : Les lésions anatomiques restent individualisées.
- OPT-02-R11 : Une fonction totalement neutralisée ne peut pas subir de pénalité fonctionnelle supplémentaire.
- OPT-02-R12 : Les afflictions peuvent continuer à occasionner des dommages physiques malgré une fonction déjà neutralisée.
- OPT-02-R13 : Aucun cumul ne contourne une résistance ou une immunité.
- OPT-02-R14 : Les traitements réussis conservent leur efficacité immédiate et leur universalité selon leur périmètre d'application.
- OPT-02-R15 : Aucun cumul ne doit permettre un contrôle permanent artificiel.
- OPT-02-R16 : Les plafonds et coefficients seront déterminés par simulation.

Répartition approuvée comme modèle candidat à expérimenter ; aucune efficacité technique démontrée. AFF, ANA, AUD-02, AUD-03 et AUD-06 restent applicables. Aucun coefficient, simulation, changement Godot ou fusion.


### COM-BENCH V1 — OPT-03 validé en conception

Accord « go » en réponse à la proposition de validation des seize règles et d'examen des quinze combinaisons élémentaires.

- OPT-03-R01 : Chaque élément possède ses propres propriétés mesurables.
- OPT-03-R02 : Aucune unité de mesure universelle n'est imposée.
- OPT-03-R03 : Les quantités élémentaires restent distinctes des afflictions.
- OPT-03-R04 : Une interaction explicitement autorisée peut réduire, neutraliser ou dissiper une quantité élémentaire, sans changement d'état de matière simulé.
- OPT-03-R05 : Toute interaction respecte les quantités disponibles et les apports identifiés ; les transitions entre afflictions suivent exclusivement leurs règles validées.
- OPT-03-R06 : Aucun changement d'état de la matière simulé, partiel ou complet. Les transitions explicites entre afflictions restent distinctes et binaires.
- OPT-03-R07 : Plusieurs éléments peuvent coexister.
- OPT-03-R08 : Les éléments peuvent être localisés sur une partie anatomique, un équipement ou une zone.
- OPT-03-R09 : L'environnement peut alimenter continuellement une exposition élémentaire.
- OPT-03-R10 : Les propriétés des matériaux influencent les interactions.
- OPT-03-R11 : La disparition d'un élément ne supprime pas automatiquement les afflictions autonomes.
- OPT-03-R12 : Une interaction élémentaire ne répare pas automatiquement les lésions ; les traitements réparateurs explicitement validés restent applicables.
- OPT-03-R13 : Les traitements validés conservent leur efficacité immédiate.
- OPT-03-R14 : Les interactions élémentaires et transitions entre afflictions ne doivent jamais produire de boucle infinie.
- OPT-03-R15 : Les quantités persistantes et leurs sources doivent être sauvegardables.
- OPT-03-R16 : Les coefficients des interactions élémentaires autorisées seront déterminés par simulation.

Propriétés candidates : feu (intensité thermique, exposition), froid (refroidissement, exposition), foudre (puissance, conductivité, propagation), eau (quantité, saturation, immersion), vent (force, direction, durée), terre (quantité, masse, résistance, absorption). Les quinze paires élémentaires restent à examiner ; aucune nouvelle interaction approuvée par cette validation. Aucun coefficient, simulation, changement Godot ou fusion.


### COM-BENCH V1 — Registre des quinze paires élémentaires

Registre des quinze combinaisons approuvées en conception ; audit transversal en cours. Aucun produit élémentaire ni changement d'état de matière n'est généré automatiquement ; les terrains et effets dédiés restent distincts.

- EL-01 : Feu + Froid : opposition thermique — validé en conception
- EL-02 : Feu + Foudre : inflammation conditionnelle — validé en conception
- EL-03 : Feu + Eau : séchage, extinction — validé sans changement d'état simulé
- EL-04 : Feu + Vent : propagation ou extinction — validé en conception
- EL-05 : Feu + Terre : étouffement, protections et dégradation — validé en conception
- EL-06 : Froid + Foudre : indépendance par défaut — validé en conception
- EL-07 : Froid + Eau : synergie trempage et gel sans changement d'état simulé — validé en conception
- EL-08 : Froid + Vent : synergie thermique conditionnelle — validé en conception
- EL-09 : Froid + Terre : indépendance et complémentarité thérapeutique — validé en conception
- EL-10 : Foudre + Eau : amplification et propagation électrique — validé en conception
- EL-11 : Foudre + Vent : indépendance par défaut — validé en conception
- EL-12 : Foudre + Terre : protection conditionnelle — validé en conception
- EL-13 : Eau + Vent : séchage et complémentarité thérapeutique — validé en conception
- EL-14 : Eau + Terre : absorption et complémentarité thérapeutique — validé en conception
- EL-15 : Vent + Terre : protection mécanique et stabilisation — validé en conception

#### EL-01 — Feu et Froid, validé

Accord « go » sur les dix règles proposées.

- EL-01-R01 : Le feu et le froid peuvent s'opposer thermiquement.
- EL-01-R02 : Leur opposition dépend de leur puissance et de leur exposition effective.
- EL-01-R03 : Les interactions tiennent compte de la localisation.
- EL-01-R04 : Une neutralisation partielle est possible.
- EL-01-R05 : Une puissance résiduelle peut provoquer une nouvelle affliction compatible si ses conditions propres sont satisfaites, conformément à AEL-06 et COM-RES-07.
- EL-01-R06 : Le feu et le froid peuvent coexister sur des zones différentes.
- EL-01-R07 : Les résistances, immunités et matériaux restent déterminants.
- EL-01-R08 : Les lésions préexistantes persistent après neutralisation.
- EL-01-R09 : Aucune interaction élémentaire ni transition d'affliction ne doit provoquer de boucle infinie (OPT-03-R14).
- EL-01-R10 : Les coefficients seront déterminés par simulation.

Les traitements déjà validés restent applicables : feu contre gel, froid contre brûlure selon conditions ; excès susceptible de provoquer brûlure ou gel. Pas de neutralisation automatique entre afflictions, ni de réparation automatique. Aucun coefficient, simulation, changement Godot ou fusion.


#### EL-02 — Feu et Foudre, validé

Validation explicite de l'utilisateur : « Je valide ».

- EL-02-R01 : Le feu et la foudre sont indépendants par défaut.
- EL-02-R02 : La foudre peut produire un effet thermique.
- EL-02-R03 : La foudre peut enflammer un matériau compatible.
- EL-02-R04 : Le feu n'amplifie pas systématiquement la foudre.
- EL-02-R05 : La foudre n'amplifie pas systématiquement le feu.
- EL-02-R06 : Les dommages thermiques et électriques sont évalués séparément, sans double comptage.
- EL-02-R07 : Les brûlures et la paralysie peuvent coexister.
- EL-02-R08 : Les résistances et immunités propres à chaque effet restent applicables.
- EL-02-R09 : Les matériaux et l'anatomie déterminent les conséquences possibles.
- EL-02-R10 : Les sources initiales et secondaires restent identifiables.
- EL-02-R11 : Aucune interaction ne doit produire de boucle infinie.
- EL-02-R12 : Les seuils et coefficients seront déterminés par simulation.

Aucun coefficient, simulation, changement Godot ou fusion.


#### EL-03 — Feu et Eau, validé avec correction

Validation explicite : « je valide mais je refuse les transformations partielle qui von venir complexifier le jeu ». Cette décision remplace les autorisations antérieures de transformation élémentaire partielle (OPT-03-R06, AUD-08, INT-40). Elle ne supprime pas les réductions d'intensité, accumulations, neutralisations partielles (EL-01-R04), ni les afflictions anatomiques localisées : ces mécanismes sont distincts des transformations élémentaires. Les modalités de granularité et les seuils restent à spécifier. La référence comparative Genshin reste historique, non normative.

- EL-03-R01 : Le feu et l'eau peuvent s'opposer thermiquement.
- EL-03-R02 : L'eau peut réduire ou éteindre un feu compatible.
- EL-03-R03 : Le feu peut réchauffer et réduire le trempage, sans simulation d'évaporation.
- EL-03-R04 : Aucun changement d'état de matière simulé.
- EL-03-R05 : Les quantités disponibles et les apports extérieurs sont pris en compte.
- EL-03-R06 : Le feu résiduel peut provoquer une brûlure sous réserve de ses conditions propres et des immunités (AEL-06).
- EL-03-R07 : Vapeur exclue des mécaniques.
- EL-03-R08 : Retirée (aucune brûlure liée à une mécanique de vapeur).
- EL-03-R09 : Retirée (aucune réduction de visibilité liée à une mécanique de vapeur).
- EL-03-R10 : Condensation exclue.
- EL-03-R11 : L'immersion maintient une exposition à l'eau tant que la cible reste immergée.
- EL-03-R12 : Les traitements par l'eau précédemment validés restent applicables.
- EL-03-R13 : L'extinction d'une brûlure ne répare pas automatiquement les lésions.
- EL-03-R14 : Les résistances, immunités et matériaux restent déterminants.
- EL-03-R15 : Aucune création artificielle de matière ni boucle infinie n'est autorisée.
- EL-03-R16 : Les coefficients seront déterminés par simulation.

Aucun coefficient, simulation, changement Godot ou fusion.


#### EL-04 — Feu et Vent, validé avec simplification générale

Validation explicite : « je valide mais pas de vapeur ni de condensation, on n’ajoute pas de transformation d’état pour ne pas complexifier le jeu ». Cette décision prévaut sur toutes les propositions antérieures de changements d'état de matière, y compris les exemples de vapeur, condensation, évaporation, fonte et congélation physiques. Les transitions entre afflictions explicitement validées, les traitements, intensités et lésions restent distincts et conservés. Les références historiques de benchmark ne sont pas normatives. Aucun nouveau produit d'interaction simulé n'est ajouté automatiquement.

- EL-04-R01 : Le vent peut amplifier un feu existant.
- EL-04-R02 : Un vent suffisamment puissant peut éteindre un feu compatible.
- EL-04-R03 : Le vent peut propager les flammes dans sa direction.
- EL-04-R04 : La propagation nécessite des conditions compatibles, des quantités et apports identifiés, et respecte les matériaux et la causalité (OPT-03-R05, R10 ; AEL-07).
- EL-04-R05 : Le vent chaud peut traiter le gel.
- EL-04-R06 : Un vent excessivement chaud peut provoquer une brûlure.
- EL-04-R07 : Le vent peut disperser un effet de fumée compatible explicitement défini par une compétence. Aucune simulation autonome de fumée, production automatique par interaction élémentaire ou propagation volumétrique ; aucune mécanique de vapeur (ARB-01, option A).
- EL-04-R08 : Le vent seul ne crée pas de feu.
- EL-04-R09 : Aucun changement d'état de matière simulé.
- EL-04-R10 : Les résistances et immunités restent applicables.
- EL-04-R11 : Aucune propagation infinie.
- EL-04-R12 : Les seuils seront déterminés par simulation.

Aucun coefficient, simulation, changement Godot ou fusion.


#### EL-05 — Feu et Terre, validé

Validation explicite : « je valide ».

- EL-05-R01 : La terre et le feu sont indépendants par défaut.
- EL-05-R02 : La terre peut étouffer ou éteindre un feu compatible.
- EL-05-R03 : Une protection de terre peut réduire les dégâts thermiques.
- EL-05-R04 : Le feu peut dégrader une protection de terre.
- EL-05-R05 : Le feu peut détériorer un pansement d'argile.
- EL-05-R06 : Un pansement détruit peut laisser reprendre un saignement non guéri.
- EL-05-R07 : Le feu peut endommager les parties pétrifiées selon leur résistance.
- EL-05-R08 : Aucune transformation d'état de la matière.
- EL-05-R09 : Aucun nouveau matériau produit par interaction.
- EL-05-R10 : Les résistances et immunités restent applicables.
- EL-05-R11 : Les lésions préexistantes persistent.
- EL-05-R12 : Les seuils et coefficients seront déterminés par simulation.

Aucun coefficient, simulation, changement Godot ou fusion.


#### EL-06 — Froid et Foudre, validé

Accord « go » sur la proposition de validation.

- EL-06-R01 : Le froid et la foudre sont indépendants par défaut.
- EL-06-R02 : Le froid ne modifie pas directement la puissance de la foudre.
- EL-06-R03 : La foudre ne neutralise pas automatiquement le gel.
- EL-06-R04 : Le froid peut aggraver les limitations fonctionnelles liées à la paralysie.
- EL-06-R05 : Le gel et la paralysie peuvent coexister.
- EL-06-R06 : Une même fonction ne subit pas de double pénalité artificielle.
- EL-06-R07 : Les dégâts de froid et de foudre sont évalués séparément.
- EL-06-R08 : Les traitements précédemment validés restent applicables.
- EL-06-R09 : Les résistances, immunités et particularités anatomiques restent déterminantes.
- EL-06-R10 : Aucune transformation d'état ni simulation de conductivité thermique.

Amplification liée au trempage uniquement si celui-ci reste actif, conformément aux règles existantes. Aucun coefficient, simulation, changement Godot ou fusion.


#### EL-07 — Froid et Eau, validé

Validation explicite : « je valide ».

- EL-07-R01 : Le trempage augmente la vulnérabilité au froid.
- EL-07-R02 : Le trempage facilite le déclenchement du gel.
- EL-07-R03 : Un froid insuffisant maintient le trempage.
- EL-07-R04 : Lorsque le seuil est atteint et que les conditions du gel sont satisfaites, le gel remplace le trempage concerné. Si l'immunité au gel empêche la transition, le trempage reste présent, sauf traitement compatible distinct (ARB-02, option A).
- EL-07-R05 : Aucune transformation partielle.
- EL-07-R06 : Aucune simulation de changement d'état de la matière.
- EL-07-R07 : L'immersion maintient l'exposition à l'eau.
- EL-07-R08 : L'eau peut aggraver le gel selon les conditions.
- EL-07-R09 : La neutralisation du gel ne répare pas automatiquement les lésions.
- EL-07-R10 : Les résistances et immunités restent applicables.
- EL-07-R11 : Aucune création de surface glacée par cette interaction.
- EL-07-R12 : Les seuils et coefficients seront déterminés par simulation.

R11 n'interdit pas les terrains naturellement glacés. Aucun coefficient, simulation, changement Godot ou fusion.


#### EL-08 — Froid et Vent, validé

Validation explicite : « je valide ».

- EL-08-R01 : Le froid et le vent sont indépendants par défaut.
- EL-08-R02 : Le vent froid peut provoquer ou aggraver le gel.
- EL-08-R03 : Le vent neutre n'aggrave pas automatiquement le gel.
- EL-08-R04 : Le vent chaud peut réduire ou neutraliser immédiatement le gel.
- EL-08-R05 : Un vent excessivement chaud peut provoquer une brûlure.
- EL-08-R06 : Les effets thermiques et mécaniques sont évalués séparément.
- EL-08-R07 : Un vent puissant peut provoquer un déséquilibre ou une chute.
- EL-08-R08 : Les limitations fonctionnelles ne sont pas artificiellement multipliées.
- EL-08-R09 : Les résistances, immunités et particularités anatomiques restent applicables.
- EL-08-R10 : Les lésions préexistantes persistent après traitement.
- EL-08-R11 : Aucune transformation d'état ni simulation météorologique complexe.
- EL-08-R12 : Les seuils et coefficients seront déterminés par simulation.

Aucun coefficient, simulation, changement Godot ou fusion.


#### EL-09 — Froid et Terre, validé

Validation explicite : « je valide ».

- EL-09-R01 : Le froid et la terre sont indépendants par défaut.
- EL-09-R02 : Le froid ne fragilise pas automatiquement les protections de terre.
- EL-09-R03 : La terre ne neutralise pas automatiquement le gel.
- EL-09-R04 : Le froid n'aggrave pas automatiquement la pétrification.
- EL-09-R05 : Le froid ne détériore pas spécifiquement les pansements d'argile.
- EL-09-R06 : Les traitements du saignement par le froid et la terre peuvent coexister.
- EL-09-R07 : Les traitements des fractures par le froid et la terre peuvent se compléter.
- EL-09-R08 : Aucun cumul thérapeutique ne crée de guérison artificielle.
- EL-09-R09 : Les résistances, immunités et propriétés anatomiques restent applicables.
- EL-09-R10 : Aucune transformation d'état ni création de nouveaux matériaux.

Aucun coefficient, simulation, changement Godot ou fusion.


#### EL-10 — Foudre et Eau, validé

Validation explicite : « je valide ».

- EL-10-R01 : Le trempage augmente la vulnérabilité à la foudre.
- EL-10-R02 : Le trempage peut amplifier les dégâts électriques.
- EL-10-R03 : Le trempage augmente le risque de paralysie électrique.
- EL-10-R04 : L'eau seule ne provoque pas de paralysie.
- EL-10-R05 : La foudre peut rebondir entre des cibles conductrices conformément aux règles REB-01 à REB-20, qui définissent notamment l'ordre linéaire et les interruptions.
- EL-10-R06 : Les cibles trempées, immergées ou portant du métal peuvent être conductrices.
- EL-10-R07 : Trois rebonds maximum après l'impact initial.
- EL-10-R08 : La puissance diminue à chaque rebond.
- EL-10-R09 : Une même cible ne peut être touchée deux fois par la même chaîne.
- EL-10-R10 : Les résistances et immunités sont évaluées individuellement.
- EL-10-R11 : Le cumul des facteurs de conductivité est plafonné.
- EL-10-R12 : La foudre ne supprime pas automatiquement le trempage.
- EL-10-R13 : Aucune transformation d'état de la matière.
- EL-10-R14 : Aucune propagation infinie.
- EL-10-R15 : Les coefficients seront déterminés par simulation.
- EL-10-R16 : La source initiale conserve l'attribution des dégâts indirects.

Périmètre historique des rebonds limité aux ennemis conservé provisoirement ; dégâts collatéraux sur les alliés non arbitrés à cette date. Voir désormais REB-01 à REB-19 et ARB-03. Aucun coefficient, simulation, changement Godot ou fusion.


#### EL-11 — Foudre et Vent, validé

Validation explicite : « je valide ».

- EL-11-R01 : La foudre et le vent sont indépendants par défaut.
- EL-11-R02 : Le vent ne dévie pas automatiquement la foudre.
- EL-11-R03 : Le vent n'amplifie pas directement les dégâts électriques.
- EL-11-R04 : La paralysie peut compromettre les capacités de vol.
- EL-11-R05 : Le vent peut aggraver le déséquilibre d'une cible paralysée.
- EL-11-R06 : Le séchage par le vent peut réduire la vulnérabilité électrique liée au trempage.
- EL-11-R07 : Les effets électriques et mécaniques sont évalués séparément.
- EL-11-R08 : Les limitations fonctionnelles ne sont pas artificiellement multipliées.
- EL-11-R09 : Le vent ne modifie pas les règles de propagation électrique.
- EL-11-R10 : Les résistances, immunités et particularités anatomiques restent applicables.
- EL-11-R11 : Aucune création de foudre par le vent seul.
- EL-11-R12 : Aucune transformation d'état de la matière.

Aucun coefficient, simulation, changement Godot ou fusion.


#### EL-12 — Foudre et Terre, validé

Accord « go » sur la proposition de validation.

- EL-12-R01 : La foudre et la terre sont indépendantes par défaut.
- EL-12-R02 : Une protection de terre adaptée peut réduire les dégâts électriques.
- EL-12-R03 : La terre ne confère pas automatiquement une immunité électrique.
- EL-12-R04 : La terre ne neutralise pas directement la paralysie.
- EL-12-R05 : L'absorption du trempage par la terre réduit la vulnérabilité électrique associée.
- EL-12-R06 : La pétrification ne confère pas automatiquement une résistance électrique.
- EL-12-R07 : La foudre ne détériore pas spécifiquement les pansements d'argile ou les attelles minérales.
- EL-12-R08 : Les règles de conductivité des métaux restent inchangées.
- EL-12-R09 : Les règles de propagation électrique REB-01 à REB-20 restent applicables.
- EL-12-R10 : Les résistances, immunités et matériaux restent déterminants.
- EL-12-R11 : Aucune transformation d'état ni création de nouveaux matériaux.
- EL-12-R12 : Aucune simulation complexe de conductivité des sols.
- EL-12-R13 : Les coefficients de protection seront déterminés par simulation.

Aucun coefficient, simulation, changement Godot ou fusion.


#### EL-13 — Eau et Vent, validé

Validation explicite : « je valide ».

- EL-13-R01 : Le vent peut neutraliser le trempage par séchage.
- EL-13-R02 : Le traitement agit immédiatement si sa puissance est suffisante.
- EL-13-R03 : Une puissance insuffisante réduit l'intensité du trempage.
- EL-13-R04 : Une puissance excessive peut provoquer un déséquilibre.
- EL-13-R05 : Le vent ne neutralise pas l'immersion tant que la cible demeure dans l'eau.
- EL-13-R06 : Le séchage réduit les vulnérabilités associées au trempage.
- EL-13-R07 : Les traitements du silence par l'eau (purification magique) et le vent peuvent se compléter selon SIL-T01 à SIL-T07 et l'arbitrage du 30 novembre 2026.
- EL-13-R08 : Les traitements de l'aveuglement par l'eau (purification oculaire magique) et le vent (dissipation magique des obstacles à la vision) peuvent se compléter dans la limite des fonctions anatomiques disponibles, sans régénération automatique des organes visuels détruits, selon la validation du 30 novembre 2026.
- EL-13-R09 : Le vent peut exploiter des appuis fragilisés par l'eau.
- EL-13-R10 : Aucun cumul thérapeutique ne crée de guérison artificielle.
- EL-13-R11 : Les lésions préexistantes persistent.
- EL-13-R12 : Les résistances et immunités restent applicables.
- EL-13-R13 : Aucune transformation d'état ni création de nouveau produit élémentaire.
- EL-13-R14 : Les seuils et coefficients seront déterminés par simulation.

Aucun coefficient, simulation, changement Godot ou fusion.


#### EL-14 — Eau et Terre, validé

Validation explicite : « je valide ».

- EL-14-R01 : La terre peut neutraliser le trempage par absorption.
- EL-14-R02 : Une puissance suffisante entraîne un traitement immédiat.
- EL-14-R03 : Une puissance insuffisante réduit l'intensité du trempage.
- EL-14-R04 : L'absorption ne neutralise pas l'immersion.
- EL-14-R05 : L'eau peut dégrader une protection de terre compatible.
- EL-14-R06 : L'eau peut détériorer un pansement d'argile.
- EL-14-R07 : Un pansement détruit peut laisser reprendre un saignement non guéri.
- EL-14-R08 : L'eau ne détériore pas automatiquement les attelles minérales.
- EL-14-R09 : Les traitements du poison et de la corrosion peuvent se compléter.
- EL-14-R10 : Les traitements magiques de la pétrification (PET-T01 à PET-T10) restent applicables, sans simulation de changement d'état de la matière (OPT-03-R06).
- EL-14-R11 : La stabilisation et la régénération des fractures peuvent se compléter.
- EL-14-R12 : Aucun cumul thérapeutique ne crée de guérison artificielle.
- EL-14-R13 : Les résistances, immunités et matériaux restent déterminants.
- EL-14-R14 : Aucune création de boue ni de nouveau produit élémentaire.
- EL-14-R15 : Aucune simulation de changement d'état de la matière.
- EL-14-R16 : Les coefficients seront déterminés par simulation.

Aucun coefficient, simulation, changement Godot ou fusion.


#### EL-15 — Vent et Terre, validé

Validation explicite : « je valide ».

- EL-15-R01 : Le vent et la terre sont indépendants par défaut.
- EL-15-R02 : Une protection de terre peut réduire les effets mécaniques du vent.
- EL-15-R03 : Un vent suffisamment puissant peut endommager une protection de terre.
- EL-15-R04 : La terre peut neutraliser le déséquilibre terrestre en stabilisant les appuis.
- EL-15-R05 : La terre ne neutralise pas directement le déséquilibre aérien.
- EL-15-R06 : Le vent peut neutraliser le déséquilibre terrestre et aérien.
- EL-15-R07 : Un vent excessif peut provoquer ou aggraver un déséquilibre.
- EL-15-R08 : Le vent peut provoquer un déplacement forcé.
- EL-15-R09 : Le vent ne détériore pas spécifiquement les pansements d'argile ou les attelles minérales.
- EL-15-R10 : Les lésions préexistantes persistent après traitement.
- EL-15-R11 : Les résistances, immunités et matériaux restent déterminants.
- EL-15-R12 : Aucun nouveau produit élémentaire ni changement d'état.
- EL-15-R13 : Aucune simulation complexe d'érosion.
- EL-15-R14 : Les seuils et coefficients seront déterminés par simulation.

Aucun coefficient, simulation, changement Godot ou fusion.


#### Audit transversal élémentaire — cycle 1

Contrôle structurel : 15 combinaisons et 191 références EL-R, dont règles retirées conservées pour traçabilité. AEL-01 à AEL-05 : harmonisation TRE-T01, registre des produits candidats, OPT-03-R04 et R05, référence INT-23. Corrections documentaires conformes aux décisions explicites antérieures. Audit sémantique exhaustif, arbitrage des rebonds alliés, ordre intra-phase, coefficients et tests restaient ouverts à cette date ; voir les cycles suivants pour les décisions REB et COM-RES. Aucun changement Godot, simulation ou fusion.


#### Audit transversal élémentaire — cycle 2

Relecture des 191 références EL-R et confrontation aux règles AFF, ANA, FIN, AUD et OPT-02/03. Constats documentaires, non preuves runtime.

- AEL-06 : préciser les conditions de déclenchement d'une affliction lorsque les dégâts sont entièrement absorbés ; immunités distinctes et aucun contournement selon AUD-04. Arbitrage restant.
- AEL-07 : démontrer la terminaison des chaînes malgré les modifications anatomiques successives ; AUD-01 applicable, tests à préparer.
- AEL-08 : préciser la combinaison des limitations fonctionnelles partielles et compensations selon ANA et AUD-02 ; aucune double neutralisation.
- AEL-09 : harmonisation documentaire OPT-03-R12, R14 et R16 avec exclusion des changements d'état simulés.
- AEL-10 : proposition d'expliciter la symétrie des interactions, traitements, résistances et afflictions entre héros et ennemis ; ANA-14 couvre déjà l'anatomie. Validation utilisateur restante.

AEL-09 corrigée ; autres constats ouverts à cette date. Voir désormais le cycle 3, REB-01 à REB-19, COM-RES-01 à COM-RES-10 et CTRL-01 à CTRL-10 ; le mécanisme numérique de contrôle permanent reste à sélectionner après simulation. Aucun coefficient, test runtime, changement Godot ou fusion.


#### Audit transversal élémentaire — cycle 3 : décisions utilisateur validées

Validations explicites du 1er décembre 2026 dans la conversation de conception : AEL-06/07/08/10, option C pour les dégâts collatéraux, arrêt en extrémité de ligne, option A pour les obstacles non conducteurs et six compléments REB, dix garanties RES corrigées et dix garanties CTRL. Les identifiants RES proposés sont renommés COM-RES pour éviter la collision avec les ressources. Ce registre complète les cycles historiques sans les effacer ; leurs mentions d'arbitrages ouverts sont historiques pour ces décisions. Validation de conception uniquement.

##### Immunités

- AEL-06-R01 : Une immunité à une affliction est absolue, y compris face aux synergies.
- AEL-06-R02 : Une immunité aux dégâts ne constitue pas automatiquement une immunité aux afflictions.
- AEL-06-R03 : Une attaque entièrement bloquée ne déclenche pas une affliction exigeant une blessure effective.
- AEL-06-R04 : Une affliction indépendante des dégâts peut être appliquée si ses propres conditions sont satisfaites, y compris par un sort dédié.

##### Terminaison

- AEL-07-R01 : Toutes les conséquences d'une action restent rattachées à son événement d'origine.
- AEL-07-R02 : Une conséquence secondaire ne réinitialise pas les limites de propagation de cet événement.
- AEL-07-R03 : Une modification anatomique réelle peut déclencher une nouvelle conséquence conformément à AUD-01.
- AEL-07-R04 : La limite de sécurité couvre toute la chaîne, branches secondaires comprises.
- AEL-07-R05 : L'interruption d'une propagation anormale ne supprime pas les blessures déjà valablement produites.
- AEL-07-R06 : Les limites définitives seront déterminées et vérifiées par simulation.

##### Fonctions

- AEL-08-R01 : Chaque fonction possède une capacité effective de 0 à 100 %, interne et pas nécessairement affichée.
- AEL-08-R02 : Plusieurs afflictions peuvent limiter une fonction sans comptabiliser plusieurs fois une incapacité identique.
- AEL-08-R03 : Les blessures physiques restent distinctes de leurs conséquences fonctionnelles.
- AEL-08-R04 : Une compensation restaure uniquement les capacités qu'elle permet effectivement de récupérer.
- AEL-08-R05 : La disparition d'une affliction entraîne une réévaluation tenant compte des autres afflictions présentes.
- AEL-08-R06 : Les formules de combinaison et coefficients restent soumis aux simulations.

##### Symétrie

- AEL-10-R01 : Héros et ennemis utilisent les mêmes règles fondamentales d'affliction.
- AEL-10-R02 : Les interactions élémentaires suivent les mêmes règles pour les deux camps.
- AEL-10-R03 : Les résistances et immunités dépendent des caractéristiques de la cible, non de son camp.
- AEL-10-R04 : Les traitements suivent les mêmes conditions d'efficacité.
- AEL-10-R05 : Les différences anatomiques, biologiques, magiques et matérielles restent applicables.
- AEL-10-R06 : Un changement de camp ne modifie pas automatiquement les afflictions, blessures, résistances ou immunités.

##### Rebonds

- REB-01 : Une compétence précise si ses rebonds peuvent atteindre les alliés.
- REB-02 : Par défaut les rebonds restent limités aux ennemis.
- REB-03 : Une compétence autorisant les dégâts collatéraux peut atteindre les deux camps.
- REB-04 : Les propriétés conductrices sont identiques pour tous les combattants.
- REB-05 : Trois rebonds maximum après l'impact initial.
- REB-06 : Une même cible ne peut être touchée deux fois dans une chaîne.
- REB-07 : La puissance diminue à chaque rebond.
- REB-08 : Protections, résistances et immunités s'appliquent individuellement.
- REB-09 : Les rebonds suivent la disposition linéaire des combattants.
- REB-10 : La propagation s'arrête au dernier ennemi ou héros de la ligne.
- REB-11 : Aucun retour en arrière après avoir atteint l'extrémité.
- REB-12 : Trois rebonds constituent un maximum, non une obligation.
- REB-13 : Chaque chaîne possède une direction unique.
- REB-14 : La propagation suit l'ordre des combattants dans cette direction.
- REB-15 : Un combattant non conducteur interrompt la chaîne (option A).
- REB-16 : Le trempage ou l'immersion peuvent rendre conducteur un combattant dépourvu de métal.
- REB-17 : La conductivité est évaluée au moment de chaque rebond.
- REB-18 : Les dégâts indirects restent attribués à la source initiale.
- REB-19 : Un allié non ciblable par la compétence interrompt la chaîne, même s'il est conducteur ; aucun saut ni transmission sans dégâts à travers cet allié. Option A (ARB-03) explicitement validée le 1er décembre 2026.
- REB-20 : Un combattant conducteur et ciblable, immunisé aux dégâts électriques, peut transmettre le rebond sans subir ces dégâts. L'immunité aux dégâts ne supprime pas automatiquement la conductivité ; les autres conditions de propagation et immunités aux afflictions restent applicables. CTG-04 option A explicitement validée le 1er décembre 2026.

##### Résolution

- COM-RES-01 : Respect de l'ordre causal des événements.
- COM-RES-02 : Respect des priorités explicites des compétences sans contourner immunités, conditions anatomiques ou garanties fondamentales.
- COM-RES-03 : Les effets nuisibles précèdent les traitements uniquement en cas de simultanéité réelle sans ordre causal ni priorité explicite préexistante.
- COM-RES-04 : Aucun effet différé n'est artificiellement anticipé.
- COM-RES-05 : Aucun effet déjà résolu n'est appliqué une seconde fois.
- COM-RES-06 : Les immunités restent absolues dans leur périmètre.
- COM-RES-07 : Les conséquences secondaires respectent leurs propres protections et conditions de déclenchement.
- COM-RES-08 : Aucun traitement ne guérit une lésion hors de son périmètre.
- COM-RES-09 : À état initial, actions et tirages aléatoires identiques, le résultat est identique.
- COM-RES-10 : La fin du combat ne peut interrompre une résolution valablement engagée.

##### Contrôle permanent

- CTRL-01 : Aucun contrôle artificiel ne doit neutraliser indéfiniment un combattant.
- CTRL-02 : L'alternance des afflictions ne doit pas contourner cette protection.
- CTRL-03 : Les effets sont évalués selon les fonctions réellement affectées.
- CTRL-04 : Les incapacités anatomiques réelles restent applicables.
- CTRL-05 : La protection contre le contrôle ne constitue pas un traitement.
- CTRL-06 : Les dégâts physiques associés restent applicables selon leurs règles.
- CTRL-07 : Les immunités naturelles restent absolues.
- CTRL-08 : Les mêmes règles s'appliquent aux héros et ennemis.
- CTRL-09 : Le mécanisme retenu doit être compréhensible par le joueur.
- CTRL-10 : Les trois solutions sont comparées par simulation avant sélection définitive.

AUD-05 : conserver les neuf phases existantes (identification, protections, calcul, effets directs, anatomie, interactions secondaires, fonctions, survie/fin, enregistrement). FIN, INIT et les garanties transactionnelles restent applicables. AEL-09 demeure applicable : aucune transformation d'état simulée ni produit élémentaire nouveau. AUD-06 : comparer résistance progressive, rendement décroissant (candidat prioritaire) et protection temporaire ; aucune sélection définitive avant simulation. Coefficients, seuils et preuves techniques restent ouverts. Gel documentaire non prononcé ; revue indépendante et contrôle sémantique exhaustif restent nécessaires. Aucun changement Godot, SaveManager, simulation ou fusion.


#### Audit final des interactions — corrections documentaires

COR-F01 à COR-F05 : renvois complémentaires dans 26 entrées de la matrice normative ; harmonisation de TRE-T05 et INT-GE07. INT-R02 distingue affliction et élément actif ; AUD-04 et AEL-06 distinguent affliction interdite et incapacité anatomique réelle. Les traitements cités restent soumis à leurs conditions détaillées, sans extension automatique. AUD-01 et AEL-07 encadrent les chaînes INT-74 et INT-78 ; leur terminaison reste à démontrer par simulation. Aucune nouvelle mécanique ni coefficient. Revue indépendante et contrôle sémantique exhaustif des règles élémentaires restent ouverts.


#### Audit élémentaire — corrections rédactionnelles

Sept références EL clarifiées sans nouvel arbitrage. EL-13-R07 : traitement magique du silence par l'eau confirmé par validation historique explicite ; EL-13-R08 : purification oculaire magique par l'eau et traitements antérieurement validés à respecter sans extension automatique. ARB-01 et ARB-02 restaient ouverts à cette date ; voir les arbitrages élémentaires finaux validés ci-dessous. ARB-03 enregistré dans REB-19. Revue indépendante et simulations non réalisées.


#### Arbitrages élémentaires finaux — validation explicite du 1er décembre 2026

- ARB-01 : option A validée. Fumée limitée aux effets explicitement définis par certaines compétences ; aucune simulation autonome, production automatique par interaction élémentaire ni propagation volumétrique. Dispersion par le vent uniquement pour un effet compatible. Effets tactiques précis à définir lors de la conception des compétences.
- ARB-02 : option A validée. Si l'immunité au gel empêche la transition, le trempage est maintenu sauf traitement compatible distinct. L'immersion reste indépendante et maintient l'exposition. AEL-06, AUD-08, EL-07 et OPT-03 restent applicables.
- ARB-03 : option A précédemment validée et enregistrée dans REB-19.

Les mentions historiques d'arbitrages ouverts ne prévalent pas sur ces décisions. Validation de conception uniquement ; revue indépendante, contrôle transversal et simulations restent nécessaires avant gel ou intégration selon leurs critères respectifs.


#### Dossier de revue indépendante avant gel — périmètre afflictions et éléments

Socle de comparaison : commit 86666df9f0917758983ca0434dc3c4f3e85d96a1 et décisions historiques du 30 novembre et du 1er décembre 2026. Réconciliation CTG-01/02 et PAR-T : SIL-T01, PAR-T01, EL-13-R07/R08 harmonisés ; quatre mentions historiques contextualisées. Aucun nouvel arbitrage.

Mandat du relecteur indépendant : vérifier les 78 paires normatives (et non la matrice préliminaire), 191 références EL dont deux retirées, 22 AEL, 19 REB, 10 COM-RES, 10 CTRL ; confronter AFF, ANA, AUD, INIT, FIN, ARCH-12 et les contrats de sauvegarde. Examiner les deux directions des interactions, les immunités, les lésions persistantes, les fonctions compensables, la terminaison, le contrôle permanent, les rebonds, l'ordre causal, la symétrie et la persistance. Vérifier la fidélité aux décisions originales et l'absence de nouvelles mécaniques implicites. Consigner chaque constat avec identifiant, preuve, gravité et correction proposée ; distinguer contradiction documentaire et hypothèse à tester. Ne pas modifier le moteur ni fixer les coefficients. Le gel exige résolution des contradictions bloquantes et revue indépendante effective ; les preuves de simulation et le choix du mécanisme CTRL restent à produire. Aucun gel prononcé.


#### Addendum au dossier de revue indépendante — CTG-04

CTG-04 option A validée explicitement ; REB-20 et renvois EL-10-R05/EL-12-R09 actualisés. Le périmètre de revue comprend désormais 20 REB et 62 garanties complémentaires (22 AEL, 20 REB, 10 COM-RES, 10 CTRL). Cas à vérifier : cible conductrice ciblable immunisée aux dégâts électriques, allié non ciblable, obstacle non conducteur, limite de trois rebonds et immunités aux afflictions. CTG-03 : vérifier qu'un traitement électrique ne réapplique pas automatiquement la paralysie ; CTG-05 : terminaison des transitions sous immersion continue ; CTG-06 : protection contre contrôle sans restauration anatomique. Ces trois cas restent à tester, pas de nouveau choix de gameplay. Revue indépendante non exécutée, gel non prononcé.


#### Réconciliation #673 → #691 — contrôle ciblé du 4 décembre 2026

Socle main 0554905bcfe6b9072be12d33876420ebabd30773 ; bloc #673 préservé à partir de 391fda4f368764d59fbedbc3aceb82f74d264aa9 ; réconciliation fcbbf82c6d2c6b1a289481b1228f5be380142358. Neuf workflows PR réussis sur cette dernière révision. Contrôle documentaire ciblé, non revue indépendante ni qualification runtime.

- REC-01 — Initiative : la décision du 30 novembre remplace explicitement les dispositions aléatoires INIT-07/11/12/18/19 ; INIT-05/09/10/13/14/15/16/17/20 et V4.2 restent applicables. Conserver ordre verrouillé, créneaux, PA et données de départage à la reprise selon V8.3 ; tester reprise à mi-round et égalités, sans recalcul ni PA supplémentaire. Aucun format de stockage choisi.
- REC-02 — Défenses : DEF-02/03/04/06/11–18/20 restent applicables. Distinguer recours à un autre moyen de défense naturelle, défense secondaire si la principale est impossible, et déclenchement d'une technique préparée ou interception admissible. Aucun second essai passif automatique après échec. La priorité et le cumul des protections concurrentes restent à qualifier ; ne pas déduire une interdiction des interceptions ou un déclenchement gratuit supplémentaire. Vérifier notamment perte de capacité entre préparation et déclenchement, défense incompatible, échec et reprise de sauvegarde.
- REC-03 — Afflictions : AFF-03/04/11/18/20, ANA-19/20, FIN-02/05/06/18/20, AUD-01/03/05, COM-RES-01/04/05/10 et V8.3 imposent persistance et causalité sans double résolution ni anticipation. Vérifier interruption/reprise aux frontières durables, conservation des identités, intensités, échéances, lésions et sources, sans nouveau tirage. Aucun schéma SQLite ni modification SaveManager décidé ici.

Dossier de revue : contrôler REC-01–03 et le mandat indépendant déjà inscrit ci-dessus (78 paires normatives, 191 références EL, 22 AEL, 20 REB, 10 COM-RES, 10 CTRL), avec preuves et gravité des constats. Aucun gel ni validation expérimentale revendiqués. Les contrôles ciblés sont documentés ; revue indépendante, qualification des priorités défensives et tests restent ouverts. Avant de proposer les prochains choix, effectuer une recherche Internet pertinente et présenter les sources consultées.


#### Réconciliation MAP-BENCH — 5 décembre 2026

CI e6b8c4d0ca2683ff1cac13d24571e9cdf3e96293 : 1581 tests Python réussis ; benchmark initial à 10000 états indéterminé sur region_150_c4 et dungeon_120_c4. Balayage à 20000 états : trois répétitions valides chacune, 12928 et 10288 états. Variante combinée : cinq répétitions stables, 696 états chacune, médianes 69,3 et 65,0 ms, contre 751,1 et 599,5 ms pour la référence. Mémoire région référence indéterminée sous instrumentation lors des cinq répétitions ; aucune garantie de performance production. Comparaison historique ligne de bilan MAP-BENCH : 71,2 et 68,1 ms, mêmes états région. Le benchmark run.py utilise explicitement 20000 états, option 10000 conservée et balayage inchangé. Aucun changement de l'oracle V1.10, des attentes, des générateurs ou des variantes. Nouvelle CI requise ; pas de nouvelle qualification mondiale sans régression démontrée. Recherche Internet avant prochain choix important.


## Vision directrice — références graphiques, gameplay, HUD et cartographie (5 décembre 2026)

**Statut : objectifs de conception approuvés pour inscription par l’utilisateur ; qualification technique, artistique et ergonomique non réalisée.**

- No Rest for the Wicked : cible de qualité visuelle, profondeur, relief, éclairages, textures et atmosphère ; aucune reproduction des ressources originales.
- Darkest Dungeon : référence de profondeur tactique, combats de profil et richesse fonctionnelle des menus. Exigence explicite de l’utilisateur : « pour le hud je le veux plus clair et intuitif que darkest Dungeon ». La lisibilité et l’intuitivité priment sur la reproduction de son interface.
- Slay the Spire : référence de cartographie à nœuds et embranchements, sans remplacer les règles mondiales, régionales et de donjons déjà validées.
- Préserver l’identité sino-gothico-dark fantasy, les personnages 2D articulés, les corps réutilisables par physionomie et les équipements interchangeables. Godot reste le moteur actuel ; rendu hybride 2.5D à qualifier, Blender et Spine facultatifs, aucun achat ni migration autorisé par cette inscription.

### Qualification proposée, non exécutée
Réutiliser les laboratoires existants : tranche verticale avec décor de temple chinois abandonné, Seth et Mathilde, deux ennemis, combat jouable, HUD, inventaire et carte à dix nœuds. Mesurer performances à 1080p et 1440p, temps de production et qualité visuelle. HUD : hiérarchie des informations, cibles et conséquences prévisibles, coûts et conditions des compétences, afflictions lisibles, infobulles contextuelles, comparaison d’équipement, contrastes et taille des textes, navigation cohérente. Comparer à Darkest Dungeon par tâches équivalentes : temps de compréhension, clics, erreurs, réussite et appréciation utilisateur ; fixer les seuils avant les essais. Aucun résultat de supériorité revendiqué. Ne pas rouvrir les qualifications closes sans justification objective.

Trace : échanges utilisateur du 5 décembre 2026 demandant l’inscription au document maître et précisant le HUD. Avant de proposer les prochains choix liés à cette décision, effectuer une recherche Internet pertinente et présenter les sources consultées. Préserver les décisions antérieures ; aucune modification du gameplay, des sauvegardes ou du code par cet addendum.

### Bibliothèques LITD : couverture des rubriques de référence (2026-12-03)

- [Bilan de couverture](../research/LITD1_BILAN_COUVERTURE_BIBLIOTHEQUES_2026-12-03.md) : 19 bibliothèques, 83 rubriques d’index enrichies par des applications et des conditions de vérification. Fiches et annexes expérimentales, aucun changement de canon ni essai de jeu ; sources externes en `REFERENCE_ONLY`. Index et catalogues gelés conservés. Configurations, implémentations et résultats de CI ne découlent pas de ce décompte.

- [Registre des études par sous-thème](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : la couverture des 83 rubriques n’est pas une étude exhaustive des sous-thèmes. Première cartographie de 1 037 entrées non dédupliquées ; quatre premières études documentaires et épreuves proposées, non exécutées. Les index gelés et les décisions de production restent inchangés.

### Bibliothèques LITD : études des thèmes et des sous-thèmes (2026-12-03)

- [Registre de suivi](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : compteurs désormais séparés. Une synthèse du thème Surfaces picturales et huit études de sous-thèmes rédigées au total. Ce lot ajoute les articulations humaines, la réflexion, la gorge et la soie. L’inventaire de 1 037 occurrences reste provisoire ; aucun essai de jeu effectué, aucune décision de référence modifiée.
- Passe suivante, bibliothèque Peintures : étude du mur (9 études de détail au total) et comparaison de la notice, du catalogue et des références initiales avec l’index. Le registre conserve 54 candidats complémentaires à qualifier, séparément des 1 037 occurrences de l’index. Aucun essai exécuté.
- Études suivantes : bois, toile, panneau et rouleau. Treize études de détail rédigées au total, dont sept dans la rubrique Surfaces ; la synthèse demeure distincte. Les critères de lecture et les contre-épreuves sont consignés sans changement de décision ni exécution d’essai.
- Le lot suivant ajoute parchemin, paravent, plafond et manuscrit : les onze sous-thèmes d’index de Surfaces ont une étude de détail (17 sous-thèmes documentés au total). La qualification des compléments culturels et les études des autres rubriques restent ouvertes ; aucun changement de conception ou de production.

### Bibliothèques LITD : grammaires picturales (2026-12-03)

- [PEI-02 : synthèse et treize études](../../litd_universe/libraries/paintings/ETUDE_GRAMMAIRES_PICTURALES.md). Les procédés sont documentés comme hypothèses artistiques et de lisibilité, sans décision ni essai sur le jeu. Le [registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) porte le total à deux synthèses de thème et trente études de détail. Les candidatures hors index restent suivies à part.

### Bibliothèques LITD : qualification des références picturales (2026-12-03)

- [PEI-04 : synthèse et treize études](../../litd_universe/libraries/paintings/ETUDE_DONNEES_UTILES.md), indépendantes des surfaces et grammaires. Champs distincts pour preuve matérielle, composition, contexte, perception et conditions d’usage. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : trois synthèses et quarante-trois études de détail, dont trente-sept sous-thèmes d’index de la bibliothèque Peintures. Aucun essai de jeu ni nouveau choix de production.
- Sept études de la rubrique Sujets (portrait, groupe, bataille historique, paysage, ville, architecture et nature morte) sont ajoutées. Le registre atteint cinquante études de détail, dont quarante-quatre pour Peintures. La synthèse de Sujets et ses quatorze autres études restent ouvertes.

### Bibliothèques LITD : couverture de l’index Peintures (2026-12-03)

- [PEI-01 Sujets](../../litd_universe/libraries/paintings/ETUDE_SUJETS_PICTURAUX.md) : synthèse et vingt et une études, dont quatorze rédigées dans le dernier lot. Peintures atteint quatre synthèses de thème et 58 études pour ses 58 entrées d’index. Les 54 candidats issus du recoupement de la notice, du catalogue et des références restent à qualifier. Pour toutes les bibliothèques, le [registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) passe à 4 synthèses et 64 études. Aucun essai ni nouveau choix de production.

### Bibliothèques LITD : premiers compléments Peintures (2026-12-03)

- Le [registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) relie 18 études complémentaires PEI-C14 à C31 aux applications de Peintures. Elles approfondissent les cas chinois, coréens et japonais et apportent des contrepoints persans, ottomans, sud-asiatiques, éthiopiens, centre-asiatiques et mésoaméricains. La diversité des supports ne prouve ni équivalence culturelle ni droit de réemploi. Les points communs réutilisables sont des relations de composition, de lisibilité et d’attribution, pas des motifs. 36 compléments restent à examiner ; les compteurs d’index restent 4/83 thèmes et 64/1 037 sous-thèmes. Aucun essai ni nouveau choix de production.

### Bibliothèques LITD : lisibilité picturale et conditions de transfert (2026-12-03)

- Le [registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) relie 18 nouveaux compléments PEI-C34, C35 et C39 à C54. Ils distinguent les fonctions de la ligne, du contraste, du regard, de la météo et des vues composites, et explicitent les limites de réemploi des références océaniennes et territoriales. La lumière symbolique et les polyptyques sont traités séparément dans C52. Les épreuves proposées visent silhouettes, repères jouables et lecture du récit ; rien ne change dans le gameplay et aucun essai n’a été exécuté. Peintures atteint 36 compléments sur 54 ; le décompte d’index global reste 4/83 thèmes et 64/1 037 sous-thèmes.

### Bibliothèques LITD : clôture documentaire bornée de Peintures (2026-12-03)

- [Bilan Peintures](../../litd_universe/libraries/paintings/BILAN_ETUDES_PEINTURES.md) : étude des quatre thèmes, des 58 entrées d’index et des 54 compléments recensés, dont 18 nouveaux dans ce lot. Cas bornés et références uniquement. Le [registre général](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) reste à 4/83 thèmes et 64/1 037 sous-thèmes d’index. Aucun essai exécuté ni arbitrage de production ; autres bibliothèques ouvertes. Prochaine priorité suggérée : exploiter les besoins des bancs existants pour traiter les entrées Matériaux et textures, puis Environnements.

### Bibliothèques LITD : matériaux, textures et provenance (2026-12-03)

- [MAT-02 Paramètres PBR/conception](../../litd_universe/libraries/materials_textures/ETUDE_PARAMETRES_PBR_CONCEPTION.md) et [MAT-04 Méthode](../../litd_universe/libraries/materials_textures/ETUDE_METHODE_TEXTURES.md) : deux synthèses et vingt nouvelles études de détail, en complément de la rugosité et de la réflexion déjà rédigées. Les comparaisons distinguent le rôle des valeurs peintes, du relief local et des traces d’usage ; la méthode sépare références et actifs dont la provenance doit être démontrable. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : Matériaux et textures atteint 2/4 thèmes et 22/68 entrées ; l’ensemble des bibliothèques atteint 6/83 thèmes et 84/1 037 sous-thèmes d’index. Aucun essai exécuté, aucun actif tiers importé, aucun réglage ou choix de production adopté. Prochaine priorité documentaire : Familles et États de vie, puis recoupement des mentions hors index.

### Bibliothèques LITD : familles de matériaux (2026-12-03)

- [MAT-01 Familles](../../litd_universe/libraries/materials_textures/ETUDE_FAMILLES_MATERIAUX.md) : synthèse et études distinctes des 30 entrées d’index. Les comparaisons séparent la structure, les couches de finition et les dépôts, et visent la lecture des équipements et des passages. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : Matériaux et textures atteint 3/4 thèmes et 52/68 entrées ; ensemble des bibliothèques, 7/83 thèmes et 114/1 037 sous-thèmes d’index. Aucun essai exécuté, aucun actif externe importé et aucune décision ou scène modifiée. Les 16 États de vie et le recoupement hors index restent à traiter.

### Bibliothèques LITD : états de vie des matériaux (2026-12-03)

- [MAT-03 États de vie](../../litd_universe/libraries/materials_textures/ETUDE_ETATS_DE_VIE.md) : synthèse et 16 études de détail ; comparaison d’un état initial et de traces de façonnage, de reprise ou d’altération. La bibliothèque Matériaux et textures atteint 4/4 thèmes et 68/68 entrées **de son index**, sans clôture du recoupement des compléments de la notice, du catalogue et des références initiales. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 8/83 thèmes et 130/1 037 sous-thèmes d’index à l’échelle des 19 bibliothèques. Aucun essai exécuté, aucun actif tiers repris, aucune règle modifiée.

### Bibliothèques LITD : compléments de matériaux et textures (2026-12-03)

- [Recoupement](../../litd_universe/libraries/materials_textures/BILAN_RECONCILIATION_MATERIAUX.md) de la notice, du catalogue et des références initiales : 73 candidats hors index recensés, 18 étudiés. Les comparaisons distinguent structure du matériau, revêtement, organisation des joints et indices d’entretien ; la laque est traitée avec provenance culturelle située, sans import d’actif ni reprise de motifs. 55 compléments restent à examiner. Compteurs d’index inchangés : 4/4 thèmes et 68/68 entrées pour Matériaux et textures, 8/83 thèmes et 130/1 037 entrées tous domaines. Aucun essai exécuté, aucune décision ni règle du jeu modifiée.

### Bibliothèques LITD : compléments de métaux et de fibres (2026-12-03)

- [Matériaux et textures, deuxième passe hors index](../../litd_universe/libraries/materials_textures/BILAN_RECONCILIATION_MATERIAUX.md) : 21 études complémentaires (12 métaux, 9 textiles/assemblages), soit 39/73 compléments recensés. Les comparaisons distinguent substrat, finition et produits d’altération pour les métaux ; fibre, tissage et forme portée pour les textiles. Pas d’identification historique d’après une seule teinte, ni transfert de motif. Compteurs d’index conservés : 4/4 thèmes et 68/68 entrées pour la bibliothèque, 8/83 et 130/1 037 au total. Restent 34 compléments ; aucun essai exécuté, aucun actif importé, aucune décision de production.

### Bibliothèques LITD : couverture du corpus Matériaux et textures (2026-12-04)

- [Bilan de réconciliation Matériaux et textures](../../litd_universe/libraries/materials_textures/BILAN_RECONCILIATION_MATERIAUX.md) : 34 nouvelles études sur bois, céramiques, verre, surfaces et création originale, portant le corpus inspecté à 4/4 thèmes, 68/68 entrées d’index et 73/73 compléments hors index. Les études restent documentaires ; aucune mise à l’épreuve en jeu, aucun actif importé, aucune décision de production. Les compteurs généraux d’index restent 8/83 thèmes et 130/1 037 sous-thèmes. La priorité documentaire suivante est Environnements : poursuivre depuis les études karst et gorge déjà au registre, sans les recompter.

### Bibliothèques LITD : climats et reliefs de l’exploration (2026-12-04)

- [ENV-01 Climat](../../litd_universe/libraries/environments/ETUDE_CLIMATS.md) et [ENV-02 Relief](../../litd_universe/libraries/environments/ETUDE_RELIEFS.md) : deux synthèses et 23 nouvelles études, ajoutées aux études conservées de gorge et de karst. Les comparaisons distinguent climat et météo, forme et possibilité de déplacement ; les épreuves proposées maintiennent la topologie et les accès de LITD. Environnements : 2/5 thèmes et 25/60 sous-thèmes d’index. [Registre général](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 10/83 et 153/1 037. Aucun essai, actif importé ou changement de règles. Eau, Sous-sol, Anthropisation et les compléments restent à couvrir.

### Bibliothèques LITD : eau et sous-sol de l’exploration (2026-12-04)

- [ENV-03 Eau](../../litd_universe/libraries/environments/ETUDE_EAU_ENVIRONNEMENTS.md) et [ENV-04 Sous-sol](../../litd_universe/libraries/environments/ETUDE_SOUS_SOL.md) : deux synthèses et 21 nouvelles études. Les comparaisons distinguent flux et accès, et volume, origine et circulation des cavités. Les épreuves proposées maintiennent la topologie canonique. Environnements atteint 4/5 thèmes et 46/60 entrées d’index ; [registre général](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 12/83 thèmes et 174/1 037 sous-thèmes. Aucun essai exécuté, actif importé ou changement de règles. Anthropisation et compléments restent ouverts.

### Bibliothèques LITD : anthropisation et couverture de l’index Environnements (2026-12-04)

- [ENV-05 Anthropisation](../../litd_universe/libraries/environments/ETUDE_ANTHROPISATION.md) : une synthèse et quatorze études sur les réseaux habités, ouvrages et trajectoires d’usage. Environnements atteint 5/5 thèmes et 60/60 entrées **de son index**, sans clôture des compléments du catalogue, de la notice et des références initiales. [Registre général](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 13/83 thèmes et 188/1 037 sous-thèmes d’index. Aucun essai, actif importé ou changement de règles. Prochaine priorité : recoupement des compléments d’Environnements.

### Bibliothèques LITD : compléments d’Environnements (2026-12-04)

- [Recoupement](../../litd_universe/libraries/environments/BILAN_RECONCILIATION_ENVIRONNEMENTS.md) de la notice, du catalogue et des références initiales : 50 candidats hors index recensés, 21 étudiés. Les comparaisons distinguent climat, couvert et topographie, et les sites patrimoniaux restent des cas situés. 29 compléments restent à examiner. Compteurs d’index inchangés : 5/5 thèmes et 60/60 entrées pour Environnements, 13/83 thèmes et 188/1 037 entrées tous domaines. Aucun essai exécuté, aucun actif importé, aucune décision ni règle du jeu modifiée.

### Bibliothèques LITD : couverture du corpus Environnements (2026-12-04)

- [Bilan de réconciliation Environnements](../../litd_universe/libraries/environments/BILAN_RECONCILIATION_ENVIRONNEMENTS.md) : 29 nouvelles études sur le large, les cavités, l’occupation et la lisibilité des phénomènes. Le corpus inspecté atteint 5/5 thèmes, 60/60 entrées d’index et 50/50 compléments hors index. Les comparaisons distinguent repères, états de décor et accès réels sans mécanique nouvelle. Aucune mise à l’épreuve en jeu, aucun actif importé, aucune décision de production. Les compteurs généraux d’index restent 13/83 thèmes et 188/1 037 sous-thèmes. Prochain chantier proposé : Végétation, en réutilisant les limites et le contexte des biomes d’Environnements.

### Bibliothèques LITD : structures végétales, cycle visuel et production (2026-12-04)

- [Structures](../../litd_universe/libraries/vegetation/ETUDE_STRUCTURES_VEGETALES.md), [Cycle visuel](../../litd_universe/libraries/vegetation/ETUDE_CYCLE_VISUEL.md) et [Production](../../litd_universe/libraries/vegetation/ETUDE_PRODUCTION_COMMUNAUTES.md) : trois synthèses et 26 études. Comparaisons des strates, des transitions observables et des modes de composition pour clarifier paysages et accès canoniques. Végétation : 3/5 thèmes et 26/48 entrées d’index ; [registre général](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 16/83 thèmes et 214/1 037 sous-thèmes d’index. Aucun essai exécuté, actif importé ou changement de règles. Adaptations, Champignons/lichens et compléments restaient ouverts à l’issue de ce lot.
- [Adaptations](../../litd_universe/libraries/vegetation/ETUDE_ADAPTATIONS_VEGETALES.md) et [Champignons/lichens](../../litd_universe/libraries/vegetation/ETUDE_CHAMPIGNONS_LICHENS.md) : deux synthèses et 22 études de détail documentent les états écologiques et les risques de fausse lecture. Couverture d’index Végétation : 5/5 thèmes et 48/48 sous-thèmes ; [registre général](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 18/83 thèmes et 236/1 037 sous-thèmes. Aucun essai ni import d’actif, aucune décision de gameplay. Le recoupement des trois documents a été traité dans le lot suivant.
- [Bilan de réconciliation Végétation](../../litd_universe/libraries/vegetation/BILAN_RECONCILIATION_VEGETATION.md) : 33 études complémentaires réparties en quatre dossiers, avec comparaison des formes, familles discrètes, milieux et cas botaniques situés. 5/5 thèmes, 48/48 sous-thèmes d’index et 33/33 compléments réconciliés sur ce corpus. [Compteurs d’index généraux](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) inchangés : 18/83 et 236/1 037. Pas d’essai, d’import, de changement de gameplay ni d’adoption de variantes. Prochaine priorité proposée : Anatomie, à partir de la préhension et des articulations déjà documentées pour qualifier les besoins du rig et des silhouettes.
- [Synthèse anatomie humaine](../../litd_universe/libraries/anatomy/ETUDE_ANATOMIE_HUMAINE.md) : 14 études nouvelles et deux études préexistantes, soit Humain 16/16 ; Anatomie 1/4 thèmes et 16/50 sous-thèmes d’index. Comparaison des appuis, volumes, silhouettes, attaches et indices de perception selon la caméra de LITD. Aucun essai de rig réalisé, aucun actif importé, aucune variation de gameplay adoptée. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 19/83 thèmes et 250/1 037 sous-thèmes d’index. Comparée, Locomotion et Créature fantastique restent ouvertes, ainsi que les compléments de la bibliothèque.
- [Synthèse anatomie comparée](../../litd_universe/libraries/anatomy/ETUDE_ANATOMIE_COMPAREE.md) : 12 nouvelles études, supports internes et externes, articulations et structures continues, surfaces portantes et répartition d’appuis. Anatomie 2/4 thèmes et 28/50 sous-thèmes d’index ; [compteurs généraux](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 20/83 et 262/1 037. Comparaisons documentaires, sans essai, import ni décision de production. Prochaine priorité : Locomotion comparée, en préservant les systèmes de déplacement canoniques.
- [Synthèse locomotion comparée](../../litd_universe/libraries/anatomy/ETUDE_LOCOMOTION_COMPAREE.md) : 12 nouvelles études d’appuis, progression et transitions. Critères proposés pour mutualiser les allures originales et éviter les faux indices d’accès ou de capacité. Anatomie 3/4 thèmes et 40/50 sous-thèmes d’index ; [compteurs généraux](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 21/83 et 274/1 037. Comparaisons documentaires, sans essai, import ni décision de production. Prochaine priorité : Créature fantastique et recoupement des compléments.
- [Synthèse anatomie des créatures fantastiques](../../litd_universe/libraries/anatomy/ETUDE_ANATOMIE_CREATURES_FANTASTIQUES.md) : 10 nouvelles études sur la cohérence entre silhouette, appuis, contraintes internes et habitat, avec épreuves graphiques non exécutées. Index Anatomie : 4/4 thèmes et 50/50 sous-thèmes. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : total 22/83 thèmes et 284/1 037 sous-thèmes. Le registre trace le premier repérage des compléments ; ils ne sont pas comptés comme étudiés. Aucun actif, essai ni changement de gameplay.
- [Bilan de réconciliation Anatomie](../../litd_universe/libraries/anatomy/BILAN_RECONCILIATION_ANATOMIE.md) : 27 compléments qualifiés étudiés (formes humaines, biomécanique visuelle, cas animaux). Anatomie : 4/4 thèmes, 50/50 sous-thèmes d’index et 27/27 compléments de ce corpus ; [compteurs généraux](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) d’index inchangés à 22/83 et 284/1 037. Aucun essai de rig, aucun actif, aucune modification du gameplay. Prochaine priorité proposée : Animations et mouvements pour exploiter les comparaisons de silhouettes et d’appuis.
- [États humains](../../litd_universe/libraries/animation_movement/ETUDE_ETATS_HUMAINS_ANIMATION.md) et [Animation LITD](../../litd_universe/libraries/animation_movement/ETUDE_PRINCIPES_ANIMATION_LITD.md) : 19 études et deux synthèses initiales. Critères proposés pour la lisibilité des états, les poses, les appuis et la stabilité des équipements en profils gauche et droit ; rig 2D et essais restent expérimentaux. Animation : 2/5 thèmes et 19/58 sous-thèmes d’index. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : total 24/83 et 303/1 037. Aucun actif, essai ou changement de gameplay. Actions, Combat et Non-humain restent ouverts.
- [Synthèse des Actions](../../litd_universe/libraries/animation_movement/ETUDE_ACTIONS_ANIMATION.md) : 19 études consacrées aux transitions, contacts et manipulations d’objets en profil. Comparaisons de poses originales, sans modification de règles, essai ou import. Animations et mouvements : 3/5 thèmes et 38/58 sous-thèmes d’index. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : total 25/83 et 322/1 037. Les rubriques Combat et Non-humain restent ouvertes, ainsi que les compléments.
- [Combat](../../litd_universe/libraries/animation_movement/ETUDE_PRESENTATION_COMBAT_ANIMATION.md) et [Non-humain](../../litd_universe/libraries/animation_movement/ETUDE_ANIMATIONS_NON_HUMAINES.md) : 20 études et deux synthèses. Les premières séparent pose, intention et résultat canonique ; les secondes comparent appuis, courbes et recouvrements des silhouettes originales. Animations et mouvements : 5/5 thèmes et 58/58 sous-thèmes d’index. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : total 27/83 et 342/1 037. Aucun actif, essai ou changement de gameplay. Recoupement des compléments à poursuivre.
- [Bilan de réconciliation Animations et mouvements](../../litd_universe/libraries/animation_movement/BILAN_RECONCILIATION_ANIMATIONS.md) : 27 compléments documentés (gestes, transitions, patrimoines et variantes animales). 5/5 thèmes, 58/58 sous-thèmes d’index et 27/27 compléments. [Compteurs d’index généraux](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) inchangés : 27/83 et 342/1 037. Documentation uniquement, sans essai, actif ni modification des règles. Prochaine priorité proposée : Vêtements et armures, pour réutiliser les études de silhouettes et de raccords d’équipement.
- [Variables vêtement](../../litd_universe/libraries/clothing_armor/ETUDE_VARIABLES_VETEMENT.md) et [Originalité](../../litd_universe/libraries/clothing_armor/ETUDE_ORIGINALITE_VETEMENT_LITD.md) : 18 études et deux synthèses initiales. Cas muséaux contextualisés, différenciation des fonctions de tenue et des signes de faction, revue des deux profils. Vêtements et armures : 2/5 thèmes et 18/53 sous-thèmes d’index. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : total 29/83 et 360/1 037. Comparaisons documentaires, sans essai, import ni décision de production. Construction, Protection et Usure restent ouvertes.
- [Construction](../../litd_universe/libraries/clothing_armor/ETUDE_CONSTRUCTION_VETEMENT.md) et [Usure](../../litd_universe/libraries/clothing_armor/ETUDE_USURE_VETEMENT.md) : 24 études et deux synthèses. Les premières distinguent plans, attaches et épaisseurs ; les secondes séparent traces de vécu et état de jeu. Vêtements et armures : 4/5 thèmes et 42/53 sous-thèmes d’index. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : total 31/83 et 384/1 037. Comparaisons documentaires, sans essai, import ni décision de production. Protection et compléments restent ouverts.
- [Synthèse Protection et silhouettes](../../litd_universe/libraries/clothing_armor/ETUDE_PROTECTION_SILHOUETTES.md) : 11 études historiques et visuelles, sans méthode de fabrication, import, essai ou décision de protection en jeu. Vêtements et armures : 5/5 thèmes et 53/53 sous-thèmes d’index. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : total 32/83 et 395/1 037. Premier repérage des compléments effectué, sans les compter comme traités.
- [Bilan de réconciliation Vêtements et armures](../../litd_universe/libraries/clothing_armor/BILAN_RECONCILIATION_VETEMENTS.md) : 30 compléments qualifiés rédigés (construction textile, tenues régionales et cas historiques visuels). 5/5 thèmes, 53/53 sous-thèmes d’index et 30/30 compléments. [Compteurs d’index généraux](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) inchangés : 32/83 et 395/1 037. Comparaisons documentaires, sans essai, import ni modification de règle. Prochaine priorité proposée : Créatures, pour réutiliser les études de formes, d’appuis et de silhouettes.
- Créatures, premier lot : [Éteint](../../litd_universe/libraries/creatures/ETUDE_CREATURES_ETEINTES.md) et [Génération LITD](../../litd_universe/libraries/creatures/ETUDE_GENERATION_CREATURES_LITD.md). 2/4 thèmes, 13/44 sous-thèmes d’index. Transferts : séparer preuve fossile et invention, puis comparer des silhouettes originales sans nouvelle mécanique. Cas de la Veilleuse de seuil proposé sur papier, non testé et non canonique. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 34/83 thèmes et 408/1 037 occurrences ; aucune réconciliation de Créatures annoncée. Suite : Vivant réel et Mythique/mythologique, puis compléments.
- Créatures, deuxième lot : [Mythique/mythologique](../../litd_universe/libraries/creatures/ETUDE_CREATURES_MYTHIQUES.md), 12 études, de la provenance des noms à la distinction entre variantes, droits d’image et usages culturels. 3/4 thèmes et 25/44 sous-thèmes d’index de Créatures. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 35/83 thèmes et 420/1 037 occurrences. Études documentaires uniquement : pas de couverture exhaustive des traditions ou des cas, ni d’adaptation validée. Suite : Vivant réel, puis réconciliation des compléments.
- Créatures, troisième lot : [Vivant réel](../../litd_universe/libraries/creatures/ETUDE_VIVANT_REEL_CREATURES.md), 19 études et une synthèse. 4/4 thèmes et 44/44 sous-thèmes de l’index de Créatures. Comparaisons d’individus et de colonies, d’habitats, de cycles et d’indices de présence, sans règle nouvelle ; les tests proposés n’ont pas été effectués. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 36/83 thèmes et 439/1 037 occurrences. Suite : comparer index, catalogue, couverture et références initiales, qualifier les compléments et expliciter les lacunes restantes.
- Créatures, [réconciliation partielle](../../litd_universe/libraries/creatures/SUIVI_COMPLEMENTS_CREATURES.md) : 14 cas du vivant, 10 des fossiles et 8 mythologiques ajoutés hors index. Comparaisons de silhouettes, appuis et indices de fossilisation, sans actifs tiers ni tests exécutés. Compteurs d’index inchangés : 36/83 thèmes et 439/1 037 occurrences. Suite : cas mythologiques situés, groupes et milieux encore ouverts.
- Créatures, [compléments mythologiques, corpus 02](../../litd_universe/libraries/creatures/COMPLEMENTS_CREATURES_MYTHES_02.md) : 13 dossiers ajoutés ; 45 compléments documentaires au total. Ne pas confondre dossier de provenance et preuve de tradition : Mapinguari reste insuffisamment sourcé pour un transfert, les références sacrées ou vivantes restent contextuelles. Aucune adaptation proposée comme canon. Index inchangé : 36/83 thèmes et 439/1 037 occurrences.
- Créatures, [comparaisons complémentaires, corpus 03](../../litd_universe/libraries/creatures/COMPLEMENTS_CREATURES_COMPARAISONS_03.md) : 7 études du vivant, 4 des fossiles et 4 mythologiques, soit 60 dossiers hors index. Morphologies comparées, cas fossiles d’Acanthostega et de reptiles marins, provenance des témoins pour Roc, Baba Yaga, Leshy et Tokoloshe. Aucun transfert expérimental ni nouveau canon. Index inchangé : 36/83 thèmes et 439/1 037 occurrences.

## Référence documentaire complémentaire — frameworks (2026-12-04)
Bibliothèque technique : [docs/research/frameworks/README.md](../research/frameworks/README.md), PR #688. Vingt domaines recensés, études complémentaires enregistrées ; aucune adoption technique déduite. Qualification Hollowbrook distincte, SQLite et générateurs propres préservés. Avant tout choix ultérieur, rechercher sur Internet et présenter les sources. Ce renvoi ne modifie aucune décision de conception.

### Clôture de la présélection documentaire frameworks — 2026-12-04
[Index consolidé](../research/frameworks/README.md) et [sélection conditionnelle](../research/frameworks/SELECTION_CANDIDATS_LITD.md), PR #688. Réconciliation ciblée V8.1–8.3, sac commun/forge, factions et simulation hybride : exigences conservées, aucune conformité des kits présumée. Présélection close, qualification et décision moteur distinctes, suspendues aux preuves Hollowbrook/ORK. SQLite, générateurs et ART-2D conservés. Ne pas rouvrir sans lacune bloquante ou preuve nouvelle ; rechercher Internet avant prochain choix. Aucun changement de règle ni fusion.

- Bibliothèque Symboles, premier lot : [Support](../../litd_universe/libraries/symbols/ETUDE_SUPPORTS_SYMBOLIQUES.md) et [Systèmes symboliques LITD](../../litd_universe/libraries/symbols/ETUDE_SYSTEMES_SYMBOLIQUES_LITD.md), 2/5 thèmes et 16/57 sous-thèmes. Distinguer support, fonction, provenance et lisibilité ; les formes originales proposées ne sont ni réalisées ni testées. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 38/83 thèmes et 455/1 037 sous-thèmes. Créatures : compléments toujours suivis séparément.

- Bibliothèque Symboles, deuxième lot : [Grammaire des signes](../../litd_universe/libraries/symbols/ETUDE_GRAMMAIRE_SYMBOLIQUE.md), 18 études, portant la couverture à 3/5 thèmes et 34/57 sous-thèmes. Comparaisons de fermeture du contour, rythme, symétrie, orientation et sceaux : aucun motif repris ni test en jeu. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 39/83 thèmes et 473/1 037 sous-thèmes. Suite : Fonctions et Sensibilité.

- Bibliothèque Symboles, troisième lot : [Fonctions](../../litd_universe/libraries/symbols/ETUDE_FONCTIONS_SYMBOLIQUES.md) et [Sensibilité](../../litd_universe/libraries/symbols/ETUDE_SENSIBILITE_SYMBOLIQUE.md), 23 études ; 5/5 thèmes et 57/57 sous-thèmes d’index. Différencier usage attesté, lecture visuelle et autorisation d’un transfert, sans réemployer de signe sensible ni créer de nouvelle règle. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 41/83 thèmes et 496/1 037 sous-thèmes. Suite : réconcilier le catalogue et les références initiales avec l’index de Symboles.
- Bibliothèque Symboles, [bilan de réconciliation](../../litd_universe/libraries/symbols/BILAN_RECONCILIATION_SYMBOLES.md) : 26 compléments explicites traités hors index. Les références contextuelles ne deviennent pas motifs de jeu ; les aires listées sont couvertes par des témoins, non par un inventaire exhaustif. Index inchangé : 41/83 thèmes et 496/1 037 sous-thèmes.

- Bibliothèque Sons et musiques, premier lot : [Foley](../../litd_universe/libraries/sound_music/ETUDE_FOLEY_LITD.md) et [Droits](../../litd_universe/libraries/sound_music/ETUDE_DROITS_AUDIO_LITD.md), 2/5 thèmes et 21/58 sous-thèmes. Distinguer geste, matière et lieu, puis séparer inspiration, prise originale et fichier réemployé. Aucun enregistrement, import, essai ni règle audio approuvée. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 43/83 thèmes et 517/1 037 sous-thèmes. Suite : ambiances du monde, impacts fictifs et musique.

- Bibliothèque Sons et musiques, deuxième lot : [Ambiances du monde](../../litd_universe/libraries/sound_music/ETUDE_AMBIANCES_MONDE.md) et [Impacts fictifs](../../litd_universe/libraries/sound_music/ETUDE_IMPACTS_FICTIFS.md), 23 études, portant la couverture à 4/5 thèmes et 44/58 sous-thèmes. Séparer ambiance, événements locaux et retours visuels de jeu ; effets de combat abstraits, ni enregistrés, ni testés ni intégrés. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 45/83 thèmes et 540/1 037 sous-thèmes. Suite : musique, puis compléments.

- Bibliothèque Sons et musiques, troisième lot : [Musique](../../litd_universe/libraries/sound_music/ETUDE_MUSIQUE_ORIGINALE_LITD.md), 14 études, portant la couverture à 5/5 thèmes et 58/58 sous-thèmes d’index. Comparer familles instrumentales, texture, temps musical et silence sans reprise d’œuvre ou de captation. Aucun test ni intégration. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 46/83 thèmes et 554/1 037 sous-thèmes. Suite : réconcilier catalogue et références initiales, y compris cas instrumentaux et acoustiques non détaillés.

- Bibliothèque Sons et musiques, [bilan de réconciliation](../../litd_universe/libraries/sound_music/BILAN_RECONCILIATION_SONS_MUSIQUES.md) : catalogue et références initiales reliés à 28 dossiers hors index (13 instruments et composition, 10 acoustique, 5 bruitages et voix). Comparaisons de propagation par zones, d’enveloppes musicales et de matière ; aucune captation importée, aucun essai exécuté, aucun changement de règle ni de moteur. Couverture d’index inchangée : 46/83 thèmes et 554/1 037 sous-thèmes.

- Bibliothèque Effets visuels, [Atmosphère](../../litd_universe/libraries/visual_effects/ETUDE_ATMOSPHERE_VFX.md) : première synthèse et 12 études d’index (1/5 thèmes, 12/49 sous-thèmes). Comparer profondeur peinte, voiles et particules selon origine, trajectoire et lecture des silhouettes ; la vapeur reste documentaire, aucune simulation météo, transformation partielle, règle d’affliction ni effet intégré. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 47/83 thèmes et 566/1 037 sous-thèmes. Suite : Fluides et Énergie/nature, en conservant les exclusions validées.

- Bibliothèque Effets visuels, [Fluides](../../litd_universe/libraries/visual_effects/ETUDE_FLUIDES_VFX.md) et [Énergie/nature](../../litd_universe/libraries/visual_effects/ETUDE_ENERGIE_NATURE_VFX.md) : 18 études, soit 3/5 thèmes et 30/49 sous-thèmes d’index. Comparer surface, contact, trajet et résidu pour les fluides ; émission, lisibilité, persistance et photosensibilité pour les effets lumineux. Condensation strictement documentaire ; pas de transformation d’état, règle, effet intégré ni test exécuté. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 49/83 thèmes et 584/1 037 sous-thèmes. Suite : Destruction et Fantastique LITD.

- Bibliothèque Effets visuels, [Destruction](../../litd_universe/libraries/visual_effects/ETUDE_DESTRUCTION_VFX.md) et [Fantastique LITD](../../litd_universe/libraries/visual_effects/ETUDE_FANTASTIQUE_LITD_VFX.md) : 19 études, soit 5/5 thèmes et 49/49 sous-thèmes d’index. Les comparaisons distinguent matériau, contact et retombée ainsi que source, anticipation, émission, interaction et fin du signal. Aucun effet intégré, test exécuté ou changement de règles. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 51/83 thèmes et 603/1 037 sous-thèmes. Suite : réconcilier catalogue et références initiales d’Effets visuels.

- Bibliothèque Effets visuels, [bilan de réconciliation](../../litd_universe/libraries/visual_effects/BILAN_RECONCILIATION_EFFETS_VISUELS.md) : catalogue et références initiales recoupés ; 20 dossiers hors index (16 phénomènes et 4 dossiers de grammaire/production). Précise ce qui est transposable en image et ce qui reste documentaire (dont vapeur et condensation), contrôle de lisibilité adossé à la fiche HUD existante. Pas d’intégration, d’essai, de média importé ni de nouvelle règle. Couverture d’index inchangée : 51/83 thèmes et 603/1 037 sous-thèmes.

- Bibliothèque Univers et lore commun : [Canon](../../litd_universe/libraries/shared_lore/ETUDE_STATUTS_CANON_LORE.md), [Cohérence](../../litd_universe/libraries/shared_lore/ETUDE_COHERENCE_LORE.md) et [Séparation](../../litd_universe/libraries/shared_lore/ETUDE_SEPARATION_LORE_JEUX.md), 3/4 thèmes, 17/37 sous-thèmes. Le README et l’index n’ont pas la même granularité de statuts ; aucune équivalence automatique, promotion ou modification du canon. Distinguer dates, causes et conséquences et séparer fait de monde, présentation et système spécifique. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 54/83 thèmes et 620/1 037 sous-thèmes. Suite : Registres (20 entrées) et compléments.

- Bibliothèque Univers et lore commun : [Registres](../../litd_universe/libraries/shared_lore/ETUDE_REGISTRES_LORE.md), 20 études reliant faits rapportés, sources, époques, lieux et titres. Les analogies historiques restent documentaires ; aucune nouvelle fiche canonique, règle, date ou épreuve exécutée. Couverture d’index de la bibliothèque : 4/4 thèmes et 37/37 sous-thèmes. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 55/83 thèmes et 640/1 037 sous-thèmes. Suite : réconcilier catalogue et références initiales.

- Bibliothèque Univers et lore commun : [bilan de réconciliation](../../litd_universe/libraries/shared_lore/BILAN_RECONCILIATION_LORE_COMMUN.md), 20 dossiers hors index (10 témoins historiques et 10 axes de l’Univers). Distinguer chronologie interne, contexte historique de référence et ce qu’un acteur peut connaître. L’écart de vocabulaire des statuts reste documenté, sans décision ni modification du canon, de la carte ou du gameplay. Couverture d’index inchangée : 55/83 thèmes et 640/1 037 sous-thèmes.

- Bibliothèque Cultures et architectures : [Habitat](../../litd_universe/libraries/cultures_architecture/ETUDE_HABITAT_ARCHITECTURE.md) et [Lecture LITD](../../litd_universe/libraries/cultures_architecture/ETUDE_LECTURE_ARCHITECTURE_LITD.md), 24 études pour 2/5 thèmes et 24/68 sous-thèmes. Comparer usage, seuil, climat et matière à partir de témoins situés, sans copie de plan ni analyse tactique ou projet de construction réelle. Aucun décor, essai ou règle intégré. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 57/83 thèmes et 664/1 037 sous-thèmes. Suite : Architecture publique, puis Architecture religieuse/funéraire et Défense en lecture exclusivement historique et artistique.

- Bibliothèque Cultures et architectures : [Architecture publique](../../litd_universe/libraries/cultures_architecture/ETUDE_ARCHITECTURE_PUBLIQUE_LITD.md), 22 études pour 3/5 thèmes et 46/68 sous-thèmes. Distinguer services, usages collectifs et infrastructure de circulation, sans reproduction de monument ni modification d’une carte, d’une économie ou d’une règle. Aucune planche testée ni actif intégré. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 58/83 thèmes et 686/1 037 sous-thèmes. Suite : Architecture religieuse/funéraire et Défense en lecture exclusivement historique et artistique.

- Bibliothèque Cultures et architectures : [Architecture religieuse/funéraire](../../litd_universe/libraries/cultures_architecture/ETUDE_ARCHITECTURE_RELIGIEUSE_FUNERAIRE.md) et [Défense, lecture historique et artistique](../../litd_universe/libraries/cultures_architecture/ETUDE_LECTURE_HISTORIQUE_DEFENSE.md), 22 études pour 5/5 thèmes et 68/68 sous-thèmes d’index. Préserver contexte rituel et funéraire, seuils et mémoire fictifs sans copie ; aucune analyse tactique, méthode de protection réelle, plan, intégration ni essai. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 60/83 thèmes et 708/1 037 sous-thèmes. Suite : réconcilier le catalogue et les références initiales hors index.

- Bibliothèque Cultures et architectures : [suivi des compléments et limites](../../litd_universe/libraries/cultures_architecture/SUIVI_COMPLEMENTS_ARCHITECTURES.md), 17 dossiers hors index ; les 10 références initiales sont qualifiées en 12 dossiers, puis 5 études du catalogue et de la notice. Distinguer architecture habitée, état patrimonial et rendu fictif ; aucune autorisation de réemploi ni validation d’un actif ou d’une règle. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 60/83 thèmes et 708/1 037 sous-thèmes d’index. Suite : matières et familles constructives, puis autres traditions et infrastructures hors index.

- Bibliothèque Cultures et architectures : [familles constructives hors index](../../litd_universe/libraries/cultures_architecture/SYNTHESE_FAMILLES_CONSTRUCTIVES_ARC.md), 19 études et 2 renvois aux études existantes (troglodyte, pilotis) pour les 21 libellés du catalogue. 36 compléments cumulés, sans modifier l’index. Distinguer matière, forme, mise en œuvre et indice visuel ; aucune performance ni lecture en jeu démontrée. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 60/83 thèmes et 708/1 037 sous-thèmes d’index. Suite : traditions régionales, infrastructures et compléments vernaculaires.

- Bibliothèque Cultures et architectures : [bilan catalogue, notice et références initiales](../../litd_universe/libraries/cultures_architecture/BILAN_RECONCILIATION_ARCHITECTURES.md), 29 dossiers régionaux ou fonctionnels ; **65 compléments hors index** et 2 renvois aux études existantes du catalogue constructif. Les différences de période, de provenance, de fonctions et d’état de conservation limitent le transfert au rendu de lieux fictifs. Périmètre documentaire rapproché, aucun inventaire mondial ni essai LITD validé. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 60/83 thèmes et 708/1 037 sous-thèmes d’index. Suite : bibliothèque Sculptures.

- Bibliothèque Sculptures : [Formes](../../litd_universe/libraries/sculptures/ETUDE_FORMES_SCULPTURE_LITD.md), 16 études pour 1/4 thème et 16/58 sous-thèmes d’index. Distinguer fond, échelle, support et fonction attestée ; pas de reproduction des œuvres, rites, dispositifs funéraires ou figures reconnaissables. Aucun essai ni actif. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 61/83 thèmes et 724/1 037 sous-thèmes. Suite : Matériaux.

- Bibliothèque Sculptures : [Matériaux](../../litd_universe/libraries/sculptures/ETUDE_MATERIAUX_SCULPTURE_LITD.md), 19 études, soit 2/4 thèmes et 35/58 sous-thèmes d’index. Séparer support, finition, intervention et attribution ; conserver les matières animales historiques comme références, sans proposition d’usage réel. Aucun essai ni actif. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 62/83 thèmes et 743/1 037 sous-thèmes. Suite : Gestes techniques et Analyse.

- Bibliothèque Sculptures : [Gestes techniques](../../litd_universe/libraries/sculptures/ETUDE_GESTES_SCULPTURE_LITD.md) et [Analyse](../../litd_universe/libraries/sculptures/ETUDE_ANALYSE_SCULPTURE_LITD.md), 23 études, soit 4/4 thèmes et 58/58 sous-thèmes d’index. Séparer lecture de silhouette, état de surface, geste attesté et restauration ; aucune méthode de fabrication, copie, décision ou épreuve exécutée. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 64/83 thèmes et 766/1 037 sous-thèmes. Suite : rapprocher catalogue et témoins initiaux hors index.

- Bibliothèque Sculptures : [bilan catalogue et références initiales](../../litd_universe/libraries/sculptures/BILAN_RECONCILIATION_SCULPTURES.md), 23 dossiers hors index, dont les 9 références initiales ; rapprochements, renvois et limites de provenance explicites. Périmètre compris : 4/4 thèmes, 58/58 sous-thèmes d’index, aucune œuvre, signe ni pratique transposés. Aucun essai ni actif. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 64/83 thèmes et 766/1 037 sous-thèmes. Suite : Mosaïques et dessins.

- Bibliothèque Mosaïques et dessins : [Mosaïque](../../litd_universe/libraries/mosaics_drawings/ETUDE_MOSAIQUE_LITD.md), 14 études pour 1/4 thème et 14/50 sous-thèmes d’index. Distinguer unité, support, bordure et champ ; la lecture d’un décor fictif ne doit ni reprendre un motif identitaire ni créer une fausse interaction. Aucun essai ni actif. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 65/83 thèmes et 780/1 037 sous-thèmes. Suite : Dessin.

- Bibliothèque Mosaïques et dessins : [Dessin](../../litd_universe/libraries/mosaics_drawings/ETUDE_DESSIN_LITD.md), 17 études, soit 2/4 thèmes et 31/50 sous-thèmes d’index. Séparer outil, support, lecture du trait et preuve ; distinguer géographie et relations entre nœuds. Les planches de vivant sont des références artistiques uniquement. Aucun essai ni actif. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 66/83 thèmes et 797/1 037 sous-thèmes. Suite : Manuscrit & signe et Extraction LITD.

- Bibliothèque Mosaïques et dessins : [Manuscrit & signe](../../litd_universe/libraries/mosaics_drawings/ETUDE_MANUSCRIT_SIGNE_LITD.md) et [Extraction LITD](../../litd_universe/libraries/mosaics_drawings/ETUDE_EXTRACTION_GRAPHIQUE_LITD.md), 19 études pour 4/4 thèmes et 50/50 sous-thèmes d’index. Séparer document, interprétation et convention graphique ; aucune copie de signes ou programmes, aucune règle ni épreuve exécutée. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 68/83 thèmes et 816/1 037 sous-thèmes. Suite : rapprocher catalogue et références initiales.

- Bibliothèque Mosaïques et dessins : [bilan catalogue et références initiales](../../litd_universe/libraries/mosaics_drawings/BILAN_RECONCILIATION_MOSAIQUES_DESSINS.md), 18 dossiers hors index dont 10 références initiales ; périmètre documentaire rapproché, 4/4 thèmes et 50/50 sous-thèmes d’index. Ne reprendre aucune œuvre, signe ni pratique ; aucune épreuve ou production réalisée. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 68/83 thèmes et 816/1 037 sous-thèmes d’index. Suite : Références artistiques.

- Bibliothèque Références artistiques : [Médiums](../../litd_universe/libraries/artistic_references/ETUDE_MEDIUMS_ARTISTIQUES_LITD.md), 27 études pour 1/4 thème et 27/91 sous-thèmes d’index. Comparer les signes lisibles sans déduire une technique de l’apparence ; garder les cas rituels et identitaires documentaires. Aucun essai, média ni actif. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 69/83 thèmes et 843/1 037 sous-thèmes. Suite : Fonctions.

- Bibliothèque Références artistiques : [Fonctions](../../litd_universe/libraries/artistic_references/ETUDE_FONCTIONS_ARTISTIQUES_LITD.md), 14 études pour 2/4 thèmes et 41/91 sous-thèmes d’index. Distinguer fonction attestée et lecture, commande et public, observation et preuve ; aucune transposition de pratiques réelles ni épreuve exécutée. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 70/83 thèmes et 857/1 037 sous-thèmes. Suite : Aires.

- Bibliothèque Références artistiques : [Aires](../../litd_universe/libraries/artistic_references/ETUDE_AIRES_ARTISTIQUES_LITD.md), 37 études, soit 3/4 thèmes et 78/91 sous-thèmes d’index. Conserver la base chinoise dominante ; distinguer attribution, lieu, époque, provenance, médium et droits. Les cas sensibles sont exclusivement documentaires. Aucun essai, média ni décision de production. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 71/83 thèmes et 894/1 037 sous-thèmes. Suite : Lecture de conception.

- Bibliothèque Références artistiques : [Lecture de conception](../../litd_universe/libraries/artistic_references/ETUDE_LECTURE_CONCEPTION_ART_LITD.md), 13 études, portant la bibliothèque à 4/4 thèmes et 91/91 sous-thèmes d’index. Distinguer structure de l’image, repérage, attribution de signal et effet ressenti ; essais proposés seulement. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 72/83 thèmes et 907/1 037 sous-thèmes. Suite : rapprochement catalogue et références initiales, hors compteurs d’index.

- Bibliothèque Références artistiques : [bilan de rapprochement](../../litd_universe/libraries/artistic_references/BILAN_RECONCILIATION_REFERENCES_ARTISTIQUES.md), les 10 références initiales relues et 13 fiches complémentaires hors index, avec renvois aux études déjà qualifiées. Couverture d’index : 4/4 thèmes et 91/91 sous-thèmes. Distinguer une source disponible d’un droit, et une lecture documentaire d’un actif autorisé. Aucun essai ni élément importé. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 72/83 thèmes et 907/1 037 sous-thèmes. Suite : Armes et objets, recherche limitée aux objets de jeu, à leurs représentations et à la conservation historique, sans instructions d’usage ou de fabrication d’armes réelles.

- Bibliothèque Armes et objets : [Récit environnemental](../../litd_universe/libraries/weapons_objects/ETUDE_RECIT_ENVIRONNEMENTAL_OBJ.md), 8 études pour 1/4 thème et 8/49 sous-thèmes d’index. Séparer indice observable, cause supposée et contexte attesté ; objets de culte exclusivement documentaires. Aucun essai, média, ajout de gameplay ou décision de production. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 73/83 thèmes et 915/1 037 sous-thèmes. Suite : Vie quotidienne.

- Bibliothèque Armes et objets : [Vie quotidienne](../../litd_universe/libraries/weapons_objects/ETUDE_VIE_QUOTIDIENNE_OBJ.md), 16 études portant la bibliothèque à 2/4 thèmes et 24/49 sous-thèmes d’index. Séparer objets reconnaissables, indices de décor et interactions existantes ; aucune instruction de contournement ou règle ajoutée. Pas d’essai, média ou actif. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 74/83 thèmes et 931/1 037 sous-thèmes. Suite : Travail.

- Bibliothèque Armes et objets : [Travail](../../litd_universe/libraries/weapons_objects/ETUDE_TRAVAIL_OBJ.md), 13 études portant la bibliothèque à 3/4 thèmes et 37/49 sous-thèmes d’index. Distinguer activité représentée, usage de l’objet et interaction de jeu ; sources patrimoniales, aucune technique d’armement, pratique de soin ni recette. Aucun essai, média ou actif. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 75/83 thèmes et 944/1 037 sous-thèmes. Suite : catégories historiques dans leur périmètre documentaire non opérationnel.

- Bibliothèque Armes et objets : [Catégories historiques](../../litd_universe/libraries/weapons_objects/ETUDE_CATEGORIES_HISTORIQUES_OBJ.md), 12 études patrimoniales et visuelles portant l’index à 4/4 thèmes et 49/49 entrées avec étude, sans qualification opérationnelle réelle (fabrication, usage, performance, portée, masse fonctionnelle et équilibre non traités). Aucun essai, média ou actif. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 76/83 thèmes et 956/1 037 sous-thèmes avec étude. Suite : rapprocher catalogue et références initiales dans le même périmètre, hors compteurs d’index.

- Bibliothèque Armes et objets : [bilan catalogue et références initiales](../../litd_universe/libraries/weapons_objects/BILAN_RECONCILIATION_ARMES_OBJETS.md), 12 renvois commentés et 5 compléments hors index. Séparer classement, provenance, usage supposé et sensibilité ; aucun procédé, attribut réel, actif ou essai. Les aspects techniques opérationnels des armes restent hors étude. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 76/83 thèmes et 956/1 037 sous-thèmes d’index avec étude. Suite : Philosophies.

- Bibliothèque Philosophies : [Usage LITD](../../litd_universe/libraries/philosophies/ETUDE_USAGES_PHILOSOPHIES_LITD.md), 5 études pour 1/3 thèmes et 5/43 sous-thèmes d’index. Distinguer fonction institutionnelle, parole située, tension dramatique et conséquence vérifiée. Aucune doctrine transposée ni épreuve exécutée. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 77/83 thèmes et 961/1 037 sous-thèmes. Suite : Questions.

- Bibliothèque Philosophies : [Questions](../../litd_universe/libraries/philosophies/ETUDE_QUESTIONS_PHILOSOPHIES_LITD.md), 21 études pour 2/3 thèmes et 26/43 sous-thèmes d’index. Distinguer preuve, interprétation, obligations et effets de présentation. Aucun syncrétisme, aucun mécanisme, actif ou essai ajouté. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 78/83 thèmes et 982/1 037 sous-thèmes. Suite : Traditions comparées.

- Bibliothèque Philosophies : [Traditions comparées](../../litd_universe/libraries/philosophies/ETUDE_TRADITIONS_PHILOSOPHIES_LITD.md), 17 études pour 3/3 thèmes et 43/43 sous-thèmes d’index. Distinguer écoles, auteurs, témoins, voix communautaires et contexte de consultation ; aucun canon, actif, pratique ou résultat de jeu ajouté. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 79/83 thèmes et 999/1 037 sous-thèmes. Suite : rapprochement du catalogue et des références initiales, hors index.

- Bibliothèque Philosophies : [bilan catalogue et références initiales](../../litd_universe/libraries/philosophies/BILAN_RECONCILIATION_PHILOSOPHIES.md), 12 références rapprochées et 8 compléments hors index. 3/3 thèmes et 43/43 sous-thèmes avec étude ; aucune doctrine, citation longue, pratique ou structure communautaire transposée. Pas d’essai, actif ni décision de production. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 79/83 thèmes et 999/1 037 sous-thèmes. Suite : Technologies.

- Bibliothèque Technologies : [TEC-01 Chaînes de production](../../litd_universe/libraries/technologies/ETUDE_CHAINES_PRODUCTION_TEC.md), [TEC-03 Comparaison mondiale](../../litd_universe/libraries/technologies/ETUDE_COMPARAISON_MONDIALE_TEC.md), [TEC-04 Canon LITD](../../litd_universe/libraries/technologies/ETUDE_CANON_TECHNOLOGIES_LITD.md), 10 études pour 3/4 thèmes et 10/38 sous-thèmes d’index. Séparer chaîne matérielle, comparaison située, principe explicatif et disponibilité canonique. Aucun essai, média ou dispositif intégré. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 82/83 thèmes et 1 009/1 037 sous-thèmes. Suite : Domaines.

- Bibliothèque Technologies : [TEC-02 Domaines](../../litd_universe/libraries/technologies/ETUDE_DOMAINES_TECHNOLOGIES_LITD.md), 28 études pour 4/4 thèmes et 38/38 sous-thèmes d’index. 28 domaines dans leur périmètre documentaire, dont médecine/hygiène et fortification non opérationnelles. Aucun actif, système ni épreuve ajouté. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 83/83 thèmes et 1 037/1 037 sous-thèmes. Suite : rapprochement catalogue et références initiales, hors index.

- Bibliothèque Technologies : [bilan catalogue et références initiales](../../litd_universe/libraries/technologies/BILAN_RECONCILIATION_TECHNOLOGIES.md), 15 références rapprochées et 7 compléments hors index. Index : 4/4 thèmes et 38/38 sous-thèmes avec étude ; aucun dispositif réel intégré, aucune qualification opératoire des sujets sensibles, aucun essai. [Registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md) : 83/83 thèmes et 1 037/1 037 occurrences d’index. Ce compteur ne constitue ni une évaluation du jeu, ni une réconciliation intégrale des compléments spécialisés de Créatures, ni un inventaire de 87 thèmes. [Audit des 19 index et présence des liens](../research/LITD1_BILAN_COUVERTURE_INDEX_BIBLIOTHEQUES.md).

- Bibliothèque Créatures : [corpus vivant spécialisé 04](../../litd_universe/libraries/creatures/COMPLEMENTS_CREATURES_VIVANT_04.md), +11 dossiers hors index (32 vivant, 14 fossiles, 25 mythologie, 71 cumulés). Les cas pas encore démontrés visuellement sont bornés au classement. Aucun média, comportement ni épreuve en jeu. [Suivi](../../litd_universe/libraries/creatures/SUIVI_COMPLEMENTS_CREATURES.md) : familles, milieux, fossiles et variantes mythologiques restent ouverts. Index global inchangé : 83/83 thèmes et 1 037/1 037 occurrences reliées dans le [registre](../research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md).

- Bibliothèque Créatures : [corpus fossiles 04](../../litd_universe/libraries/creatures/COMPLEMENTS_CREATURES_FOSSILES_04.md) et [corpus mythologies 04](../../litd_universe/libraries/creatures/COMPLEMENTS_CREATURES_MYTHES_04.md), +8 fossiles et +3 dossiers contextuels, 82 cumulés hors index. Pour les fossiles, séparer spécimen, restitution et preuve d’assemblage ; pour Mapinguari, Curupira et Chonchón, séparer médiation publique et attribution communautaire encore ouverte. Aucun actif, réemploi culturel ou essai en jeu. [Suivi](../../litd_universe/libraries/creatures/SUIVI_COMPLEMENTS_CREATURES.md) ; index inchangé : 83/83 thèmes et 1 037/1 037 sous-thèmes.

- Bibliothèque Créatures : [milieux et formes 05](../../litd_universe/libraries/creatures/COMPLEMENTS_CREATURES_MILIEUX_05.md) et [fossiles 05](../../litd_universe/libraries/creatures/COMPLEMENTS_CREATURES_FOSSILES_05.md), +13 études du vivant et +3 fossiles, 98 dossiers cumulés hors index. Des témoins individuels étayent Eurypterus et Rhamphorhynchus ; les milieux extrêmes restent des contextes de paysage. Aucune espèce, procédé, matériau réel ou rapport d’essai transférés. [Suivi](../../litd_universe/libraries/creatures/SUIVI_COMPLEMENTS_CREATURES.md) : variantes culturelles et points de qualification restent ouverts. Index global inchangé : 83/83 thèmes et 1 037/1 037 occurrences.

- Bibliothèque Créatures : [contextes mythologiques 05](../../litd_universe/libraries/creatures/COMPLEMENTS_CREATURES_MYTHES_05.md), +9 dossiers hors index ; 107 cumulés (45 vivant, 25 fossiles, 37 mythologie). Distinguer récit situé, édition et contexte régional ; aucune adaptation culturelle, actif, décision ou épreuve en jeu. [Suivi](../../litd_universe/libraries/creatures/SUIVI_COMPLEMENTS_CREATURES.md) : les voix et variantes peu documentées restent à qualifier. Les compteurs de l’index ne changent pas : 83/83 thèmes et 1 037/1 037 sous-thèmes.

- Bibliothèque Créatures : [provenance régionale 06](../../litd_universe/libraries/creatures/COMPLEMENTS_CREATURES_MYTHES_06.md) (+8 dossiers) et [matrice de statuts des compléments](../../litd_universe/libraries/creatures/MATRICE_STATUTS_COMPLEMENTS_CREATURES.md). 115 dossiers cumulés hors index ; classement des références séparé des études de groupe et des limites de transfert. Aucun actif, réemploi culturel, décision ou épreuve. Les sources de certaines variantes restent ouvertes ; l’index global ne change pas (83 thèmes et 1 037 sous-thèmes liés).

- Bibliothèque Créatures : [Vivant 06](../../litd_universe/libraries/creatures/COMPLEMENTS_CREATURES_VIVANT_06.md) et [Mythologies 07](../../litd_universe/libraries/creatures/COMPLEMENTS_CREATURES_MYTHES_07.md), +4 témoins du vivant et +4 dossiers de provenance. 123 dossiers cumulés hors index ; [matrice](../../litd_universe/libraries/creatures/MATRICE_STATUTS_COMPLEMENTS_CREATURES.md) actualisée (témoins individuels, contextes seuls et limites). Aucun trait culturel ou opérationnel, actif, décision ou épreuve ajouté. Index inchangé : 83/83 thèmes et 1 037/1 037 sous-thèmes.
- Bibliothèque Créatures : [Mythologies 08](../../litd_universe/libraries/creatures/COMPLEMENTS_CREATURES_MYTHES_08.md), 5 témoins complémentaires dont un rukh / ‘anqa d’attribution incertaine. 128 dossiers documentaires cumulés hors index ; aucun test, actif ou canon ajouté. Les 83 thèmes et 1 037 sous-thèmes d’index restent inchangés.
- Bibliothèque Créatures : [Mythologies 09](../../litd_universe/libraries/creatures/COMPLEMENTS_CREATURES_MYTHES_09.md) et [Vivant 07](../../litd_universe/libraries/creatures/COMPLEMENTS_CREATURES_VIVANT_07.md), +3 témoins de transmission et +2 études de lecture du contour. Total : 133 compléments hors index. Une notice à accès limité n’est pas une source écoutée. Aucun transfert culturel, actif, décision ni résultat en jeu.
- [Bilan des bibliothèques](../research/LITD1_BILAN_COUVERTURE_INDEX_BIBLIOTHEQUES.md) : recompte de 83 synthèses et 1 037 occurrences indexées, 19 bilans locaux et 133 dossiers Créatures hors index. L’écart avec le chiffre initial de 87 thèmes reste non attribué ; aucun changement du périmètre ni validation en jeu.

### Bibliothèque de création : protocole comparatif JEU-01 (5 décembre 2026)

- [Études comparatives de création](../research/LITD1_CREATION_JEU_VIDEO_ETUDES_COMPARATIVES.md) et [protocole de réemploi du rig 2D](../research/LITD1_JEU01_PROTOCOLE_RIG_2D.md), annexes documentaires. Le protocole exploite le constat structurel de la PR #690 à la révision `a94a9dd` ; aucun essai visuel, gain de temps ni choix d'outil n'est validé. Les sections documentaires importées de la branche #688 gardent leurs dates et ne remplacent pas les décisions de main.

### Bibliothèque de création : recette HUD et carte, JEU-02 / JEU-05 (5 décembre 2026)

- [Recette HUD et carte](../research/LITD1_JEU02_JEU05_RECETTE_HUD_CARTE.md) : dix cas documentaires reliant les règles et les contrôles existants à des tâches joueur. Lisibilité supérieure à Darkest Dungeon : objectif mesurable, non testé. Navigation à nœuds, maintien des retours et consultation sans déplacement inchangés. Aucun changement de jeu.

- Bibliothèque de création de jeu vidéo : [JEU-04, recette de localisation](../research/LITD1_JEU04_RECETTE_LOCALISATION.md). Huit cas proposés pour le HUD, la carte et le journal ; vérification documentaire des points d'entrée et des sources Godot, aucun essai exécuté. Aucun choix de langues, de format de traduction, de police ni de règle. [JEU-03, économie de l’expédition](../research/LITD1_JEU03_ECONOMIE_EXPEDITION.md) : huit cas documentaires, aucune simulation exécutée. Les deux approfondissements sont hors index des 19 bibliothèques.

- Bibliothèque de création de jeu vidéo : [JEU-08, production répétable](../research/LITD1_JEU08_PRODUCTION_REPETABLE.md). Cinq épreuves proposées, du remplacement de contenu à la boucle complète. Le témoin réduit de rendu et de lisibilité ne remplace pas le gate PC. Aucun temps mesuré, test, nouveau laboratoire ni règle.

### Bibliothèques : technologies de production (14 décembre 2026)

- [Codage en C#](../../litd_universe/libraries/technologies/PRODUCTION_CODAGE_CSHARP.md) et [Unity](../../litd_universe/libraries/technologies/PRODUCTION_UNITY_LITD.md) : deux thèmes documentaires de Technologies, reliés à la bibliothèque de création de jeu vidéo. Hors index encyclopédique historique. Aucun changement du moteur actuel, aucune dépendance adoptée, aucun prototype exécuté.


## MIG-UNITY-01 — Décision de changement de moteur (30 décembre 2026)

**Source originale :** instruction utilisateur dans la conversation LITD : « Nous passons sur unity ». Les « go » suivants autorisent la préparation documentaire, non la fusion ni un achat.

**Décision validée en conception :** Unity devient le moteur cible de LITD 1. C# est le langage de travail associé. Les références historiques à Godot comme moteur cible sont supersédées dans ce seul périmètre ; les preuves et sources historiques restent conservées. Aucune migration technique ni validation de compatibilité n'est démontrée.

**Acquis à préserver :** règles de gameplay (dont BOU-J), direction artistique 2,5D, données canoniques, bibliothèques, scénarios de tests, originaux artistiques et résultats expérimentaux. Les résultats Godot ne constituent pas des tests Unity. Suspendre les nouveaux investissements exclusivement Godot ; aucune suppression, fermeture ou fusion automatique de PR. Le choix SQLite reste une référence à requalifier pour Unity.

**Réconciliation :** #698 et #700 pour le pilotage et les recettes ; #694, #681, #667 à comparer à #697 ; #692 Hollowbrook, #690 rig, #685/#678/#669/#639 sauvegarde, #672/#616 combat : conserver les preuves et identifier les acquis transférables avant toute clôture. Les travaux des autres projets du dépôt ne sont pas modifiés.

**Choix ouverts :** version Unity, framework RPG (ORK 4, AnyRPG ou autre), pipeline de rendu et animation, dépendances, licences, coûts et configuration Codex. Aucun achat ni adoption de framework autorisé par la seule décision moteur. Avant de proposer les prochains choix liés à cette décision, effectuer une recherche Internet pertinente et présenter les sources consultées.

**Jalons provisoires :** transition documentaire 15 %, environnement Unity 15 %, framework et dépendances 20 %, architecture C# 15 %, GitHub/Codex 15 %, qualification expérimentale 20 %. Ne compter que les jalons vérifiés. Avancement global à évaluer. Critères de qualification : installation reproductible, compilation, tests, prototype 2,5D et première tranche jouable spécifiée. Pour chaque tâche Codex, préciser le modèle suffisant le moins coûteux après vérification des modèles disponibles.

**Statut :** décision utilisateur validée ; intégration documentaire proposée sur branche dédiée, réconciliation et validation officielle en attente ; implémentation et essais Unity non réalisés. Méthode V2.3 inchangée. Aucun changement de règle de jeu.


## MIG-UNITY-01 — Réconciliation documentaire #698 (31 décembre 2026)

Archive intégrale des ajouts de #698 ci-dessous, vérifiée contre son fichier source. Les prescriptions Godot et les états Codex qui suivent sont historiques, non applicables comme qualification Unity. L’ordre directeur et la limitation des travaux simultanés restent applicables. La décision Unity du 30 décembre prévaut. La PR source reste ouverte jusqu’à intégration vérifiée.


## Pilotage — feuille de route de consolidation approuvée le 6 décembre 2026

Décision utilisateur : « enregistre ça et commençons, sachant qu’il y à des pr nécessitant codex, nous nous occuperons des pr qui ne nécessitent pas codex ». Complément de pilotage à V2.3, sans remplacement des règles de conception ni des critères de validation existants.

Ordre directeur : 1. Assainir GitHub et réconcilier les acquis ; 2. Consolider les règles fondamentales ; 3. Finaliser le socle technique ; 4. Obtenir une boucle jouable complète ; 5. Qualifier la production artistique ; 6. Assembler la tranche verticale ; 7. Tester et équilibrer ; 8. Entrer en production ; 9. Atteindre l’alpha ; 10. Atteindre la bêta ; 11. Préparer la publication.

Limiter les travaux simultanés à un chantier principal et deux complémentaires réellement indépendants. Les travaux nécessitant Codex restent réservés à celui-ci ; ChatGPT traite les travaux documentaires et contrôles accessibles sans modifier les branches techniques concurrentes. Les affectations ci-dessous sont une proposition opérationnelle fondée sur les descriptions des PR, à confirmer selon les travaux réellement actifs.

- Priorité documentaire : #697, successeur de #694, #681 et #667. Préserver les sources jusqu’à démonstration de la reprise des acquis et satisfaction des réserves et protections. #673 ensuite, après contrôle des dépendances et conflits.
- Technique/Codex : #685 SQLite, #690 rig, #692 Hollowbrook pour les essais, #672 combat, #678 laboratoire de sauvegarde. Réconcilier #616 avec #672 et #639/#669 avec #685 avant toute clôture ou fusion ; ne pas supposer que ces PR sont intégralement remplacées.
- Critère du premier jalon : une base de référence cohérente, PR redondantes traitées sans perte, décisions et preuves traçables. Pas de nouvelle fonctionnalité non nécessaire au jalon. Les travaux indépendants autorisés continuent.
- Avant tout prochain choix lié à cette décision, effectuer une recherche Internet pertinente et présenter les sources consultées. Aucun nouveau choix de moteur, règle de jeu, fusion ou validation technique n’est autorisé par cette seule décision.

## ENV-CODEX-01 — Configuration et qualification initiale (6 décembre 2026)

**Statut : 🟠 EN COURS / BLOQUÉ.** La configuration privée LITD-DEV et plusieurs contrôles headless sont observés, mais la dépendance complète des laboratoires et la reproductibilité sur un nouveau runtime ne sont pas encore qualifiées. Cette entrée est un suivi d’environnement ; elle ne valide aucune règle de jeu, aucun rendu ni aucune intégration gameplay.

### Paramètres et décisions d’environnement

- L’environnement Codex Cloud **LITD-DEV** est réservé à « Only me », associé à Henolos/litd sur main. Modèle observé pour ENV-CODEX-01 : **GPT-6.2 Sol Light**, adapté aux contrôles de routine ; augmenter l’effort pour les problèmes transversaux ou les décisions d’architecture/sécurité seulement si nécessaire.
- Versions observées dans le runtime : Python **3.12.14**, Godot **4.7.2.stable.official.ed1daf0bf**, Git **2.56.1**, SQLite **3.53.1** via sqlite3 de Python. La CLI sqlite3 n’est pas présente.
- La configuration conserve Internet général, domaines prédéfinis du gestionnaire de paquets, SSH et aperçus HTTP désactivés ; aucun secret ni variable d’environnement n’est configuré. Après accord explicite de l’utilisateur, l’allowlist contient uniquement pypi.org et files.pythonhosted.org pour les paquets épinglés. Configuration toujours privée.
- Les instructions permanentes rappellent V2.3, la recherche préalable aux choix importants, le principe de moindre privilège, la préservation des artefacts, les validations distinctes, le modèle le moins coûteux suffisant et les limites des tests headless.
- Le script vérifié dans le panneau inclut les chemins XDG sous local/reports/cloud-onboarding, vérifie les versions Python/Godot/SQLite, valide les fixtures existantes sans les écraser si elles sont invalides et épingle les 12 dépendances de développement. Un changement en cours ajoute PIP_CACHE_DIR sous le cache XDG, retire --no-cache-dir et installe gameplay_lab/requirements.lock avec --require-hashes. La publication de cette révision était encore affichée « Publishing… » lors de la rédaction ; ne pas la considérer publiée ni exécutée avant vérification ultérieure.

### Preuves d’exécution dans Codex Cloud

Les opérations ci-dessous ont été exécutées dans les tâches Codex Cloud identifiées par ENV-CODEX-01, et non dans Work. Le checkout observé était /workspace/litd, commit b89a5f13920e54144293ccd21a029dd7ef2d84dd, branche work. Le statut Git et les diffs suivis sont restés inchangés ; les 201 fichiers non suivis préexistants, dont les métadonnées Godot et deux fixtures JSON, ont été préservés.

- Après la première révision publiée : pip check code 0 ; test ciblé d’équipement 1/1 ; audit de reconstruction et validateur de projet : succès ; test headless de fondation technique (17 scripts, 100 seeds déterministes) : succès ; catalogue NPC : 5 portraits et 2 feuilles contrôlés ; 456 empreintes JSON comparées sans changement.
- Une exécution manuelle du script alors publié a retourné 0, mais elle s’est déroulée dans un runtime déjà équipé et l’ancienne révision du script désactivait le cache pip : ce n’est pas une preuve d’installation fraîche. La tentative de démarrage suivante a confirmé l’identifiant de configuration source identique à la dernière révision publiée, mais le runtime n’exposait aucun journal d’installation/startup. Le contrôle manuel godot --version avec les chemins XDG a ensuite retourné exactement 4.7.2.stable.official.ed1daf0bf, code 0, zéro avertissement Fontconfig ; HEAD, statut et diffs sont restés identiques.
- Le contrôle en lecture du lock gameplay_lab/requirements.lock a trouvé six versions sur huit présentes. numpy==2.5.5 et scipy==1.18.1 étaient absents ; aucun artefact local compatible n’a été trouvé dans les caches accessibles. pip check réussissait pour l’environnement installé, mais ne couvre pas ces deux absences.
- Preuves historiques distinctes d’une exécution antérieure dans Codex Cloud au même commit : python -m pytest -q --tb=short --junitxml=local/reports/cloud-onboarding/pytest.xml (1 581 réussis, code 0) ; validations ARCH-12 (80 règles, 70 scénarios ; puis 70/70 lignes de spécification, code 0) ; audit RECONSTRUCTION_ALL_AUDIT_OK ; CI stricte Godot (7 étapes, GODOT_CI_STRICT_OK, code 0) ; hub headless ; prototype carte (19 assertions) ; génération native (100/100 références). Ces résultats historiques ne sont pas une ré-exécution après la dernière modification du script.

### Limites, clôture et suite

- L’import Godot a déjà réussi dans l’exécution historique et le contrôle de démarrage XDG a réussi dans la tâche actuelle. La ré-exécution de run_ci.sh n’a pas été faite dans ce cycle, car le runner supprime ses journaux/répertoires temporaires ; aucun artefact suivi n’a été supprimé.
- Le mode headless vérifie l’import et le fonctionnement technique selon ses scénarios, mais ne valide ni le rendu visuel observé, ni la sortie sonore audible, ni les performances GPU, ni l’ergonomie auprès d’un joueur. Les projets de capture graphique/Godot MCP repérés n’ont pas été installés : ils ajoutent des dépendances ou surfaces d’exécution non qualifiées.
- Critères restants : confirmer la publication de la révision du script et de l’allowlist ; lancer un nouveau runtime Codex LITD-DEV ; vérifier l’installation hashée des huit entrées et pip check ; exécuter des tests représentatifs du laboratoire gameplay ; comparer Git/fixtures avant-après ; effectuer ensuite une recette visuelle/audio humaine si les décisions artistiques doivent être qualifiées. Aucun merge, publication de build, dépense ou suppression n’est autorisé par cette entrée.
- Recherche préalable pour les prochaines décisions : [documentation Codex Cloud sur les environnements et l’accès réseau](https://learn.chatgpt.com/docs/environments/cloud-environments#connect-to-services), [documentation officielle Godot sur la ligne de commande et le headless](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html). Les limites observées dans ce rapport sont des constats du runtime LITD-DEV, non des garanties générales de service.

**Avancement du chantier ENV-CODEX-01 : environ 75 % (estimation ; lock manquant et publication/startup fraîche non confirmés). Avancement global LITD 1 : À évaluer.**


## ENV-CODEX-01 — addendum de qualification après exécution du script (6 décembre 2026)

**État actualisé : 🟡 À CONSOLIDER — 90 % estimés.** L’installation exacte et les contrôles de cette campagne sont désormais prouvés dans Codex Cloud. La preuve d’exécution automatique au démarrage d’un environnement vierge n’est pas disponible ; la qualification ne prétend donc pas démontrer une restauration fraîche ni un hook de démarrage. Avancement global LITD 1 : **À évaluer**.

### Configuration relue dans Work et identifiants exposés par Codex

- Dans les paramètres ChatGPT > Codex Cloud, l’environnement **LITD-DEV** est privé (« Only me ») et lié à Henolos/litd, branche main. Le fil Codex courant affichait GPT-6.2 Sol Light ; la sélection de l’emplacement et du modèle n’est pas attestée par l’API de l’exécuteur lui-même.
- Configuration source : suffixe `cecfg_51edea736e60819191adc109d27b1113`. Version source et dernière publiée : suffixe `cecfgver_6b15b543f5248191b2fab9c1c376dd34`, identiques dans le statut du runtime.
- Accès Internet public général, domaines prédéfinis du gestionnaire de paquets, SSH et aperçus HTTP : désactivés. Allowlist autorisée et vérifiée : `pypi.org`, `files.pythonhosted.org`. Aucun secret ni variable d’environnement ajouté.
- Le texte exact de l’Install script a été relu dans l’éditeur LITD-DEV ; il fixe Python 3.12, Godot 4.7.2 et SQLite 3.53.1, configure XDG et `PIP_CACHE_DIR`, épingle les 12 distributions de base, installe `gameplay_lab/requirements.lock` avec `--require-hashes`, contrôle les fixtures JSON avant usage et refuse leur écrasement si elles sont invalides. Le script est conservé dans les paramètres Codex, pas ajouté au dépôt.
- Aucun serveur MCP, plugin Godot ni compétence tierce n’a été ajouté au dépôt ou à l’environnement : les contrôles headless existants couvrent les besoins fonctionnels vérifiables ici ; un outil de capture graphique/audio élargirait les dépendances et la surface d’accès sans qualification préalable.

### Exécution exacte de l’installation

À défaut d’un journal de démarrage vérifiable, le texte du script publié a été copié depuis le panneau LITD-DEV et exécuté **une seule fois manuellement** dans `/workspace/litd`, runtime Codex courant. Code de sortie **0**, stderr vide. Ce résultat valide son exécution manuelle, pas son démarrage automatique.

- Rapport et journaux : `local/reports/cloud-onboarding/ENV-CODEX-01-v2/RAPPORT.md` et `local/reports/cloud-onboarding/ENV-CODEX-01-v2/manual-install-20261206T193224Z-UT8pem/` (`install-script.sh`, stdout/stderr/code, `versions.log`, contrôles avant/après).
- Python 3.12.14 ; Git 2.56.1 ; Godot 4.7.2.stable.official.ed1daf0bf ; SQLite embarqué 3.53.1 ; exécutable CLI `sqlite3` absent.
- Base (12) : pytest 8.4.2 ; PyYAML 6.0.4 ; jsonschema 4.26.0 ; iniconfig 2.3.1 ; packaging 26.4 ; pluggy 1.7.0 ; Pygments 2.21.0 ; attrs 26.1.0 ; jsonschema-specifications 2025.9.1 ; referencing 0.37.0 ; rpds-py 2026.9.1 ; typing-extensions 4.16.0.
- Lock labo (8) : attrs 26.1.0 ; jsonschema 4.26.0 ; jsonschema-specifications 2025.9.1 ; NumPy 2.5.5 ; referencing 0.37.0 ; rpds-py 2026.9.1 ; SciPy 1.18.1 ; typing-extensions 4.16.0. Les imports NumPy/SciPy réussissent après installation. `pip check` : code 0. Cache pip actif, `/workspace/litd/local/reports/cloud-onboarding/cache/pip`, 51 839 054 octets.
- Les wheels NumPy et SciPy ont été validées contre les hashes du lock : NumPy `704d819265e5d1064d932968e9ee85fff2103ccc78c05b878c06943ba27b8507` ; SciPy `f55fa87b6c612ecd6b058f167c53231b1d14e412efe361d3d6e38b3631c73218`.

### Qualification réellement exécutée dans Codex Cloud

Dans le runtime Codex `/workspace/litd`, commit `b89a5f13920e54144293ccd21a029dd7ef2d84dd`, branche `work` :

- Suite pytest complète : 1 581 réussites ; JUnit XML vérifié.
- Validateurs ARCH-12 : 80 règles et 70 identifiants de scénarios ; validateur de spécification : 70 lignes de scénarios et 70 lignes de traçabilité ; audit de reconstruction `RECONSTRUCTION_ALL_AUDIT_OK`.
- Import Godot strict : réussite. Fondations techniques : 17 scripts et 100 graines déterministes ; contrôles carte réussis ; génération monde : 100/100 références concordantes. Huit tests existants représentatifs de `gameplay_lab` réussis. Ces commandes et sorties sont archivées dans `local/reports/cloud-onboarding/ENV-CODEX-01-v2/`.
- L’état avant/après est concordant : HEAD inchangé, `git diff` et diff indexés vides, mêmes 201 chemins non suivis, aucune modification suivie. Fixtures inchangées : `generated_map_playtest.json` SHA-256 `a04a0005ca2b59d48692983ddaa207f958a03aadac40f7cbad4868742304ccd2` ; `world_native_reference.json` SHA-256 `cf71d3ccecb08f48b2728ba51d83cfea472af1c8123cd2fe71ea130864b0b84a`. La comparaison finale corrigée exclut les manifestes de preuve créés pendant leur collecte.

### Limites et clôture

Le mode headless vérifie l’import et les scénarios automatisés ; il ne démontre ni l’image effectivement rendue, ni les performances GPU, ni l’audio audible, ni l’ergonomie joueur ou les exports de plateforme. Ces validations demandent un poste graphique/audio et une recette humaine. Le nouvel environnement n’exposait pas de journal d’installation au démarrage ; malgré la réussite manuelle exacte, la restauration fraîche et le hook d’installation automatique restent à vérifier lors d’un runtime neuf, s’il est possible d’obtenir une preuve d’exécution. Aucune règle du jeu, dépendance de dépôt, fixture ou source suivie n’a été modifiée. Aucune fusion n’a été effectuée.

**Modèle d’usage :** GPT-6.2 Sol Light pour maintenance, exécution de tests et vérifications courantes ; Medium pour diagnostic transversal ou synthèse de preuves ; modèle/effort supérieur uniquement si une décision d’architecture ou de sécurité l’exige. Choisir à chaque mission le niveau le moins coûteux suffisant.


### Contrôle ultérieur d’une nouvelle instance Codex — démarrage automatique non prouvé (6 décembre 2026)

Un nouveau chat sélectionné sur LITD-DEV / GPT-6.2 Sol Light a lancé une nouvelle instance Cloud en lecture seule. Le contrôle n’a exécuté ni script, ni installation, ni test, et n’a créé aucun fichier. Il ne faut pas confondre cette instance avec un clone vierge : elle conserve les anciens journaux, le même HEAD et les 201 fichiers non suivis.

- Instance : `ccarenv_b64_Y2NhcmVudl9iNGExNDdjNWUwYjg4MTkxOTU1ZWIxOTMwZTU3MDk0OA`. Configuration source complète : `d52d74b85e8d1201bb1b4acbeb8dc8eb0a5555212862a82e35b6a483cd8801f7~cecfg_51edea736e60819191adc109d27b1113`. Version source et dernière publiée : `d52d74b85e8d1201bb1b4acbeb8dc8eb0a5555212862a82e35b6a483cd8801f7~cecfgver_6b15b543f5248191b2fab9c1c376dd34`, observée identique.
- Le diagnostic Cloud retourne `history_status=not_found`. Les fichiers `local/reports/cloud-onboarding/install.log` et `install-repeat.log` datés de 18:09/18:10 UTC précèdent les métadonnées de cette instance (19:40 UTC), n’en portent pas l’ID et ne prouvent aucun déclenchement automatique. Conclusion : **automatisation non prouvée**.
- Au démarrage, le venv contient les 12 versions de base, mais seulement 6/8 versions attendues du lock labo. NumPy 2.5.5 et SciPy 1.18.1 manquent et leurs imports échouent dans `.venv`. Le Python du PATH fournit NumPy 2.3.5, SciPy 1.17.0 et rpds-py 2026.6.3, donc ne correspond pas davantage aux huit versions verrouillées.
- `PIP_CACHE_DIR` et `XDG_CACHE_HOME` sont indéfinies dans le shell ; pip indique son cache désactivé. `/home/agent/.cache` fait 32 Kio ; le cache local préexistant `local/reports/cloud-onboarding/cache` fait 4,3 Mio et contient notamment des caches Godot/Fontconfig.
- HEAD reste `b89a5f13920e54144293ccd21a029dd7ef2d84dd`, branche `work`, diff suivi et index vide, 201 chemins non suivis inchangés. Les fixtures existantes concordent : `generated_map_playtest.json` 17 878 octets, SHA-256 `a04a0005ca2b59d48692983ddaa207f958a03aadac40f7cbad4868742304ccd2` ; `world_native_reference.json` 465 469 octets, SHA-256 `cf71d3ccecb08f48b2728ba51d83cfea472af1c8123cd2fe71ea130864b0b84a`.
- Aucun changement de réglage n’est nécessaire pour le moment : le panneau confirme que la version publiée contient bien l’installation hashée et les chemins de cache. La preuve manquante est un événement d’installation au démarrage, horodaté et rattaché à l’ID de cette instance ainsi qu’à la version de configuration. L’état du chantier est donc **🟣 EN ATTENTE** de cette preuve ; la réussite manuelle du script dans l’instance précédente reste établie séparément.


## ENV-CODEX-01 — addendum après publication et contrôle d’une nouvelle instance (6 décembre 2026)

**État : 🟡 À CONSOLIDER — installation, héritage du venv et chemins de cache confirmés ; déclenchement automatique de l’installation non prouvé.** Cette mise à jour complète les constats historiques ci-dessus sans les réécrire. L’ancienne instance où les variables XDG/PIP étaient absentes est conservée comme preuve chronologique ; la correction et sa vérification sont consignées ci-dessous.

### Installation et contrôles dans l’espace de préparation Codex

Dans Work, sélection GPT-6.2 Sol Light, le script exact configuré dans le brouillon LITD-DEV a été exécuté une fois dans son espace de préparation. Résultat : code 0 en 18,729 s. La copie de script utilisée a SHA-256 44d7a20b6028c334e3a17ff3f4069094abd2d2c08e9a0ce8464a7c66427ca76e. Un premier lanceur s’est arrêté avant d’appeler le script, car /usr/bin/time était absent ; le script lui-même a ensuite été exécuté une seule fois, chronométré avec time intégré à Bash. Le SHA-256 et la sortie montrent que NumPy 2.5.5 et SciPy 1.18.1 ont été téléchargés et installés sous --require-hashes ; les six autres distributions du lock étaient déjà présentes à la bonne version. La vérification de versions a couvert les huit distributions ; la validation de hash de cette exécution couvre les wheels NumPy et SciPy téléchargées, sans prétendre avoir re-téléchargé ou recalculé les hashes des six distributions déjà présentes.

- Runtime de préparation : identifiant ccarenv_b64_Y2NhcmVudl9iZTNhMjJmYmZhMjQ4MTkxYTRjMzFiNDBhYmE0ZmRmMg ; dépôt /workspace/litd, branche work, HEAD b89a5f13920e54144293ccd21a029dd7ef2d84dd, identique à origin/main. Le statut Codex a exposé le brouillon LITD-DEV, révision 1, version source se terminant par cecfgver_6b15b543f5248191b2fab9c1c376dd34. Le runtime n’exposait pas le profil de modèle effectif ; GPT-6.2 Sol Light était le choix visible de l’interface.
- Contrôles dans Codex : Python 3.12.14 ; Godot 4.7.2.stable.official.ed1daf0bf ; Git 2.56.1 ; SQLite 3.53.1 via Python. CLI sqlite3 absente. Les 12 dépendances de base et huit entrées de gameplay_lab/requirements.lock correspondent à leurs versions verrouillées ; NumPy 2.5.5 et SciPy 1.18.1 s’importent ; pip check : “No broken requirements found.”
- Cache pendant l’installation : /workspace/litd/local/reports/cloud-onboarding/cache, config et data sous le même répertoire ; PIP_CACHE_DIR sous cache/pip. Cache pip observé à 51,8 Mo. Le venv est passé d’environ 34 732 à 244 092 Kio.
- Import Godot strict --headless --path . --import --quit : accepté par le wrapper avec rejet de ERROR:. Le hub headless a démarré ; les tests carte et monde ont émis MAP_PLAYTEST_OK et WORLD_NATIVE_OK 100/100. Les tests Python ciblés de carte, génération, stockage monde et audit de reconstruction ont totalisé 29 réussites. Le premier lancement pytest a échoué à la collecte sur trois imports locaux ; la relance a ajouté tools/qa/map_generator_01 au PYTHONPATH du processus uniquement et a réussi. Le statut git et les empreintes des 3 542 chemins suivis sont restés identiques ; les deux fixtures JSON avaient les mêmes SHA-256 avant et après. L’import n’a modifié que la taille du cache ignoré .godot (189 408 à 189 412 Kio). Aucun code du jeu, lock ou fixture suivie n’a été changé.
- Journaux et relevés sont conservés dans le workspace de préparation sous local/reports/cloud-onboarding/ENV-CODEX-01.vyTNhH/ (notamment install.configured.sh, install.log, final-check.log, import.log, hub.log, map.log, pytest-retry.log, relevés Git et empreintes avant/après). Le premier lanceur incomplet est également conservé dans launcher-first.log/status. Aucun merge ni publication de jeu n’a été fait.

### Première vérification en tâche Cloud neuve

Après publication privée du snapshot préparé, un nouveau chat Codex Cloud a démarré l’instance ccarenv_b64_Y2NhcmVudl85Yjc4MmMxZjM4NTg4MTkxODg5NTZiODJkNjMxYmVlNQ, sur la version publiée cecfgver_6b15c023be408191afadc4d4db64df48. Le statut expose history_status=not_found, legacy_snapshot_available=false et records=[] ; par conséquent, l’existence des paquets à l’entrée de la tâche est démontrée, mais l’outil ne permet pas de décider si le script a été lancé automatiquement ou si les paquets proviennent directement du snapshot préparé.

- Dans cette tâche, .venv contenait déjà les huit versions exactes de gameplay_lab/requirements.lock ; NumPy et SciPy s’importaient ; pip check code 0. Le contrôle a été en lecture seule et n’a rien réinstallé.
- Cette première tâche a révélé que XDG_CACHE_HOME, XDG_CONFIG_HOME, XDG_DATA_HOME et PIP_CACHE_DIR étaient absentes du shell de tâche. La commande pip cache dir a échoué parce que le cache système sous /home/agent n’était pas accessible en écriture ; Godot a aussi imprimé des erreurs Fontconfig signalant l’absence de cache inscriptible. Ce constat est distinct de la présence du cache dans l’environnement de préparation.

### Correction durable des chemins de cache et validation après republication

Dans Work, le panneau Manage environment variables de LITD-DEV a été complété avec ces valeurs, sans modifier la allowlist, la confidentialité, l’accès réseau, les permissions SSH, le script d’installation, les instructions ou les dépendances :

- XDG_CACHE_HOME=/workspace/litd/local/reports/cloud-onboarding/cache
- XDG_CONFIG_HOME=/workspace/litd/local/reports/cloud-onboarding/config
- XDG_DATA_HOME=/workspace/litd/local/reports/cloud-onboarding/data
- PIP_CACHE_DIR=/workspace/litd/local/reports/cloud-onboarding/cache/pip

L’environnement est toujours privé (“Only me”), avec Internet public général, domaines prédéfinis du gestionnaire de paquets, SSH et aperçus HTTP désactivés ; seuls pypi.org et files.pythonhosted.org restent autorisés. La nouvelle version a été enregistrée et publiée dans Codex.

Une seconde tâche LITD-DEV fraîche, contrôlée en lecture seule, a exposé l’instance ccarenv_b64_Y2NhcmVudl80ZDA5MWVkNzE4ZTg4MTkxODExZGE1M2VjNGM0M2U4MQ et la version de configuration actuellement publiée d52d74b85e8d1201bb1b4acbeb8dc8eb0a5555212862a82e35b6a483cd8801f7~cecfgver_6b15c18e11a48191a4ab1ac6621e2fe9. Résultats :

- Les quatre variables ci-dessus sont effectivement définies dans le shell de tâche ; leurs quatre chemins existent, sont en mode 0700 et autorisent écriture/traversée selon os.access, sans création de fichier. pip cache dir renvoie exactement /workspace/litd/local/reports/cloud-onboarding/cache/pip.
- .venv est présent ; huit versions sur huit du lock concordent : attrs 26.1.0, jsonschema 4.26.0, jsonschema-specifications 2025.9.1, numpy 2.5.5, referencing 0.37.0, rpds-py 2026.9.1, scipy 1.18.1, typing-extensions 4.16.0. pip check : code 0, “No broken requirements found.”
- Cette tâche n’a exécuté aucune installation, aucun test modifiant l’état et aucune écriture dans le dépôt. La présence des huit paquets est donc validée à l’entrée de la tâche issue du snapshot ; elle ne permet toujours pas d’affirmer que l’installation automatique a été exécutée à chaque démarrage. Aucun journal d’installation rattaché à cette instance n’est exposé par le diagnostic Cloud.

### Qualification et réserves actualisées

Les contrôles réellement observés combinent : installation hashée manuelle dans l’espace de préparation ; huit paquets présents et cohérents dans une tâche neuve après publication ; chemins de cache XDG/PIP maintenant hérités dans une tâche lancée après la version corrigée ; import Godot strict, hub headless, scénarios carte/monde et 29 tests Python ciblés. Les anciennes preuves préexistantes de 1 581 tests et de CI complète restent historiques et ne sont pas présentées comme réexécutées lors de cette campagne. La CI complète n’a pas été relancée ici.

Les contrôles headless ne valident pas le rendu graphique visible, les performances GPU, l’audio audible, l’ergonomie humaine ou les exports de plateforme. Le cache Fontconfig ne fait pas l’objet d’un nouveau test Godot après l’ajout des variables persistantes ; le warning vu dans la première tâche constitue donc un problème d’environnement observé, pas une correction graphique prouvée. Le lancement automatique du script d’installation au démarrage reste indéterminé faute de journal/événement attribuable.

**Avancement du chantier ENV-CODEX-01 : 95 % estimés.** Les contrôles d’installation, de versions, de cohérence et de cache sur tâche neuve sont terminés ; la provenance automatique de l’installation au démarrage et les vérifications graphiques/audio/humaines restent à qualifier. **Avancement global LITD 1 : À évaluer.** Avant le prochain choix important, effectuer la recherche Internet pertinente conformément à V2.3.


## ENV-CODEX-01 — vérification dans une nouvelle tâche Codex Cloud liée au dépôt (7 décembre 2026)

**Statut : 🟡 À CONSOLIDER.** Une nouvelle tâche a été créée depuis l’interface Codex avec le dépôt `Henolos/litd`, l’emplacement **LITD-DEV** et le modèle affiché **GPT-6.2 Sol Light** (raisonnement Light). Le contrôle est resté en lecture seule : aucun Install script n’a été relancé, aucune réinstallation, aucun test et aucune écriture dans le dépôt.

### Instance, configuration et dépôt

- Instance Codex Cloud : `ccarenv_b64_Y2NhcmVudl8zY2E4M2RmOGRjOTg4MTkxYjRjNDdhODM4NmVhNmFkMg`.
- Configuration source : `d52d74b85e8d1201bb1b4acbeb8dc8eb0a5555212862a82e35b6a483cd8801f7~cecfg_51edea736e60819191adc109d27b1113`.
- Version utilisée et dernière version publiée, identiques : `d52d74b85e8d1201bb1b4acbeb8dc8eb0a5555212862a82e35b6a483cd8801f7~cecfgver_6b15c18e11a48191a4ab1ac6621e2fe9`.
- Checkout observé : `/workspace/litd`, branche `work`, HEAD `b89a5f13920e54144293ccd21a029dd7ef2d84dd`, identique à la référence locale `origin/main`. Aucun changement suivi ; `git diff` et `git diff --cached` vides, code 0. Deux fichiers non suivis sont les fixtures existantes. L’empreinte de `.git/index` concorde avant/après : `616a2d347ad55ad35543958a5defbff413e590b20d19bab0c277e72984b13776`.

### Versions et dépendances observées

- Interpréteur : `/workspace/litd/.venv/bin/python`, Python 3.12.14. Git 2.56.1, Godot et Blender présents dans le `PATH`. Ce contrôle n’a pas consigné de version exacte de Godot ni de SQLite ; les versions exactes constatées dans l’exécution de préparation précédente restent Python 3.12.14, Git 2.56.1, Godot 4.7.2.stable.official.ed1daf0bf et SQLite 3.53.1 via Python.
- Huit versions sur huit de `gameplay_lab/requirements.lock` vérifiées dans le venv : attrs 26.1.0, jsonschema 4.26.0, jsonschema-specifications 2025.9.1, numpy 2.5.5, referencing 0.37.0, rpds-py 2026.9.1, scipy 1.18.1 et typing-extensions 4.16.0. Les imports NumPy/SciPy réussissent aux versions 2.5.5/1.18.1. `pip check` : code 0, « No broken requirements found. »
- Le rapport de cette tâche a confirmé les métadonnées de pytest 8.4.2, PyYAML 6.0.4 et jsonschema 4.26.0. Il ne détaille pas les douze paquets de base complets ; ne pas étendre cette preuve à ceux qui ne sont pas explicitement listés.
- Variables persistantes observées : `XDG_CACHE_HOME=/workspace/litd/local/reports/cloud-onboarding/cache`, `XDG_CONFIG_HOME=/workspace/litd/local/reports/cloud-onboarding/config`, `XDG_DATA_HOME=/workspace/litd/local/reports/cloud-onboarding/data`, `PIP_CACHE_DIR=/workspace/litd/local/reports/cloud-onboarding/cache/pip`. Les répertoires sont présents. `pip cache dir` retourne le chemin `PIP_CACHE_DIR`, code 0. La politique réseau est active et limitée aux domaines PyPI autorisés.
- SHA-256 recalculés des fixtures : `data/prototypes/generated_map_playtest.json` = `a04a0005ca2b59d48692983ddaa207f958a03aadac40f7cbad4868742304ccd2` ; `data/prototypes/world_native_reference.json` = `cf71d3ccecb08f48b2728ba51b83cfea472af1c8123cd2fe71ea130864b0b84a`. Les deux correspondent aux relevés historiques ; elles restent non suivies et absentes de l’index.

### Preuve de démarrage et clôture

La tâche démontre que le venv complet est présent dans une nouvelle tâche Codex Cloud issue de la dernière configuration publiée. **Elle ne démontre pas à elle seule que l’Install script a été déclenché automatiquement au démarrage.** Le diagnostic Cloud retourne `history_status=not_found`, sans enregistrement ; aucun journal de démarrage, horodatage d’exécution du script ni code de sortie associé à cette instance n’est exposé. Les journaux d’installation antérieurs du 6 décembre ne portent pas l’identifiant de cette instance et ne suffisent pas à établir ce déclenchement. Conclusion explicite : **installation automatique au démarrage non prouvée**, bien que le venv et ses huit dépendances soient présents et cohérents.

Cette tâche n’a exécuté ni test Godot/Python, ni import de projet, ni recette graphique, audio, GPU ou humaine. Les résultats d’essais antérieurs restent séparés et ne sont pas présentés comme réexécutés. Aucune régression n’a été observée dans l’état Git ou les empreintes des fixtures.

**Avancement ENV-CODEX-01 : 97 % estimés** (tâche Cloud réellement liée au dépôt et lock complet vérifiés ; preuve d’événement d’installation automatique et qualification graphique/audio/humaine non obtenues). **Avancement global LITD 1 : À évaluer.** Avant le prochain choix important, effectuer la recherche Internet pertinente conformément à V2.3.


### Inventaire hors ligne des wheels (7 décembre 2026)

Contrôle effectué en lecture seule dans la tâche Codex Cloud LITD-DEV ci-dessus, checkout `/workspace/litd`, avec Python 3.12.14. Aucun téléchargement, aucune installation, aucune extraction/reconstruction d’archive ni modification de fichier. Aucun fichier `.whl` nommé n’a été trouvé dans le dépôt. Le cache pip contient néanmoins deux corps HTTP dont les index PyPI déjà en cache permettent de retrouver les noms de wheels ; les SHA-256 ont été recalculés et correspondent aux hashes du lock.

| Distribution verrouillée | Wheel identifiée | Tags | SHA-256 | Chemin local actuel dans le cache |
|---|---|---|---|---|
| numpy 2.5.5 | `numpy-2.5.5-cp312-cp312-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | `cp312-cp312-manylinux_2_27_x86_64`, `cp312-cp312-manylinux_2_28_x86_64` | `704d819265e5d1064d932968e9ee85fff2103ccc78c05b878c06943ba27b8507` | `/workspace/litd/local/reports/cloud-onboarding/cache/pip/http-v2/3/b/a/1/b/3ba1bc4d2c549e2261a6284f2c63461ec4309c4dd263095f6824e60a.body` |
| scipy 1.18.1 | `scipy-1.18.1-cp312-cp312-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | `cp312-cp312-manylinux_2_27_x86_64`, `cp312-cp312-manylinux_2_28_x86_64` | `f55fa87b6c612ecd6b058f167c53231b1d14e412efe361d3d6e38b3631c73218` | `/workspace/litd/local/reports/cloud-onboarding/cache/pip/http-v2/a/b/9/b/d/ab9bd6f23d39e2581d343a13e3a5c48e8a1b1f1019e959bee33c42b4.body` |

Aucune wheel locale identifiable pour les six distributions restantes : attrs 26.1.0, jsonschema 4.26.0, jsonschema-specifications 2025.9.1, referencing 0.37.0, rpds-py 2026.9.1 et typing-extensions 4.16.0. Pour chacune, chemin, tags et empreinte d’archive sont donc indisponibles. **Le lot hors ligne complet n’est pas constitué ; ne pas lancer de qualification d’installation hors ligne avant d’avoir récupéré et vérifié ces six roues.**

Caches recensés : `PIP_CACHE_DIR=/workspace/litd/local/reports/cloud-onboarding/cache/pip` : 8 fichiers, 51 945 472 octets ; `/home/agent/.cache/pip` absent ; `/workspace/litd/local/reports/cloud-onboarding/cache` : 39 fichiers, 56 393 728 octets, comprenant le cache pip ; `.pytest_cache` : 4 fichiers, 184 320 octets ; 243 répertoires `__pycache__` : 2 784 fichiers, 63 262 720 octets. Total sans double comptage du cache pip inclus dans le cache XDG : 2 827 fichiers, 119 840 768 octets (114,29 Mio).



## ENV-CODEX-01 — wheelhouse complet et qualification Godot ciblée (7 décembre 2026)

**Statut : 🟡 À CONSOLIDER.** Le lot hors ligne est maintenant complet et vérifié pour Linux x86_64 / CPython 3.12. Cette correction répond au constat précédent de six roues manquantes. La preuve du déclenchement automatique de l’Install script et la recette graphique, audio et humaine restent à obtenir.

### Wheelhouse vérifié dans Codex Cloud

Dans la tâche Codex Cloud LITD-DEV, checkout `/workspace/litd`, commit `b89a5f13920e54144293ccd21a029dd7ef2d84dd`, les huit wheels de `gameplay_lab/requirements.lock` ont été téléchargées dans `local/reports/cloud-onboarding/wheelhouse/ENV-CODEX-01-20261207/`, répertoire ignoré par Git. La commande a retourné 0. Elle n’a installé aucun paquet et n’a modifié ni le lock, ni les permissions, ni la politique réseau :

```bash
.venv/bin/python -I -B -m pip --disable-pip-version-check download \
  --no-cache-dir --index-url https://pypi.org/simple \
  --require-hashes --only-binary=:all: --no-deps \
  --dest local/reports/cloud-onboarding/wheelhouse/ENV-CODEX-01-20261207 \
  -r gameplay_lab/requirements.lock
```

Le contenu total est de 51 685 011 octets. Un contrôle indépendant a compté exactement huit fichiers, comparé chaque SHA-256 au verrou, puis vérifié versions, noms de distribution et tags avec les métadonnées internes. Chaque wheel accepte au moins un tag de l’interpréteur de cette tâche.

| Wheel | SHA-256 |
|---|---|
| `attrs-26.1.0-py3-none-any.whl` | `c647aa4a12dfbad9333ca4e71fe62ddc36f4e63b2d260a37a8b83d2f043ac309` |
| `jsonschema-4.26.0-py3-none-any.whl` | `d489f15263b8d200f8387e64b4c3a75f06629559fb73deb8fdfb525f2dab50ce` |
| `jsonschema_specifications-2025.9.1-py3-none-any.whl` | `98802fee3a11ee76ecaca44429fda8a41bff98b00a0f2838151b113f210cc6fe` |
| `numpy-2.5.5-cp312-cp312-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | `704d819265e5d1064d932968e9ee85fff2103ccc78c05b878c06943ba27b8507` |
| `referencing-0.37.0-py3-none-any.whl` | `381329a9f99628c9069361716891d34ad94af76e461dcb0335825aecc7692231` |
| `rpds_py-2026.9.1-cp312-cp312-manylinux_2_17_x86_64.manylinux2014_x86_64.whl` | `addeda51556dac7c1a2f14cda62db8b621cd12afba3091d03a96c72932387eab` |
| `scipy-1.18.1-cp312-cp312-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl` | `f55fa87b6c612ecd6b058f167c53231b1d14e412efe361d3d6e38b3631c73218` |
| `typing_extensions-4.16.0-py3-none-any.whl` | `481caa481374e813c1b176ada14e97f1f67a4539ce9cfeb3f350d78d6370c2e8` |

### Démarrage automatique et qualification graphique/audio

Le statut de l’instance indique `running` et la configuration publiée est la dernière version, mais le diagnostic Cloud retourne `history_status=not_found`. Aucun journal d’exécution automatique, horodatage ni code de sortie de l’Install script rattaché à cette instance n’est exposé. Conclusion : **le déclenchement automatique reste non prouvé** ; la réussite du téléchargement dans la tâche courante n’est pas assimilée à une installation de démarrage.

Godot `4.7.2` a été exécuté avec le pilote audio Dummy et `tools/ci/run_godot_checked.sh --reject 'ERROR:'` :

- `godot --headless --audio-driver Dummy --path . --scene res://scenes/tests/playtest_gallery.tscn --quit-after 15` : démarrage de galerie réussi.
- `godot --headless --audio-driver Dummy --path . --script res://tests/godot/test_technical_foundation_headless.gd` : `TECHNICAL_FOUNDATION_OK scripts=17 seeds=100`; les scripts compilés incluent la banque audio et le runtime SFX.
- `visual_slice_examples_audit` et `visual_slice_review_schema_audit.py` : exemples et schéma de revue validés.
- L’audit du runtime visuel et `capture_vertical_slice.py --check` échouent car le contrôleur d’animation et le script de capture référencés sont absents.
- Les audits du runtime et des directeurs audio échouent, notamment parce que `audio_director.gd` et `narrative_audio_director.gd` sont absents.

Ces échecs établissent des références de scripts manquantes dans les contrôles existants. Aucun script manquant n’a été inventé et aucune dépendance nouvelle n’a été ajoutée. Les journaux Codex sont conservés dans `local/reports/cloud-onboarding/qualification/ENV-CODEX-01-20261207/`. L’exécution headless vérifie le démarrage et la compilation selon ces scénarios ; elle ne qualifie ni l’image réellement affichée, ni la lisibilité et le rendu GPU, ni le son audible/le mix. Une recette sur écran et sortie audio avec retour humain reste nécessaire.

La documentation Godot précise que `--headless` désactive le rendu et la gestion de fenêtre ; ce mode ne peut donc pas servir de preuve visuelle. La documentation OpenAI sur les environnements hébergés décrit les commandes de préparation exécutées avant le démarrage de l’agent, mais cette tâche n’expose toujours pas leur historique d’exécution. Références consultées le 7 décembre 2026 : [environnements hébergés OpenAI](https://developers.openai.com/api/docs/guides/agents-api/environments/openai-hosted), [ligne de commande Godot 4.6](https://docs.godotengine.org/en/4.6/tutorials/editor/command_line_tutorial.html), [RenderingServer Godot](https://docs.godotengine.org/en/latest/classes/class_renderingserver.html).

### État GitHub et clôture partielle

La PR #698 est ouverte et non fusionnée. Sa branche est `docs/pilotage-consolidation-20261206`, tête vérifiée `ccbe4c60205a866d2756f143305b6bd207c8048d`. Dans le checkout Codex Cloud, la récupération de cette tête a échoué avec `CONNECT tunnel failed, response 403` ; le présent addendum est donc consigné directement sur la tête exacte via l’intégration GitHub, avec le SHA de blob courant, sans fusionner ni publier le jeu. Le wheelhouse et les journaux de qualification restent des artefacts locaux ignorés, distincts de ce commit documentaire.

**Avancement du chantier ENV-CODEX-01 : 96 % estimés.** Wheelhouse 8/8 et contrôles headless représentatifs vérifiés ; preuve d’exécution automatique, correction/qualification des références audio-visuelles manquantes et recette graphique/audio/humaine restent ouvertes. **Avancement global LITD 1 : À évaluer.** Avant le prochain choix technique important, effectuer la recherche Internet pertinente conformément à V2.3.


## ENV-CODEX-01 — installation hors ligne isolée (7 décembre 2026)

**Résultat : 🟢 INSTALLATION HORS LIGNE QUALIFIÉE — 8/8.** Après avoir complété le wheelhouse, son fonctionnement a été testé dans la même tâche Codex Cloud LITD-DEV, sans changer l’environnement virtuel normal ni réactiver l’accès réseau.

- Environnement temporaire créé sous `/tmp` et supprimé après l’essai. Installation faite exclusivement depuis `local/reports/cloud-onboarding/wheelhouse/ENV-CODEX-01-20261207/` et `gameplay_lab/requirements.lock`, avec `--no-index`, `--find-links`, `--no-cache-dir`, `--require-hashes` et `--only-binary=:all:`.
- Un filtre seccomp a refusé la création de sockets IPv4/IPv6 par le processus pip (`EPERM`) sans modification de la politique réseau Cloud. Aucun téléchargement réseau n’était possible pendant l’installation.
- Les huit versions correspondent exactement au lock. Pip 25.0.1 est l’unique outil d’amorçage du venv temporaire, et non une dépendance ajoutée au lock. `pip check` : code 0, aucune dépendance incohérente.
- Les imports NumPy 2.5.5 et SciPy 1.18.1 réussissent dans le venv temporaire. Calcul déterministe : NumPy produit `[9.0, 8.0]` ; SciPy retrouve `[2.0, 3.0]` avec une tolérance de `10⁻¹²`.
- Les relevés avant/après concordent pour HEAD et l’état Git, l’index, le fichier lock, les deux fixtures et les SHA-256 des huit wheels. Seul le venv temporaire créé pour le test a été supprimé ; le `.venv` existant reste intact.
- Journaux et relevés complets : `local/reports/cloud-onboarding/qualification/ENV-CODEX-01-20261207/offline-install/run.YGsU9D/` (répertoire ignoré par Git).

Cette preuve qualifie l’installation reproductible du lock depuis un wheelhouse sur cette plateforme. Elle ne prouve toujours pas le déclenchement automatique de l’Install script au démarrage : le diagnostic de l’instance renvoie `history_status=not_found` et aucun journal d’installation lié à l’instance n’est exposé. La qualification graphique/audio humaine reste également distincte des contrôles headless décrits dans l’addendum précédent.

**Avancement du chantier ENV-CODEX-01 : 97 % estimés.** Wheelhouse et installation hors ligne 8/8 validés ; déclenchement automatique, réparation/qualification des références de scripts audio-visuels manquantes et recette visuelle, sonore et humaine restent ouverts. **Avancement global LITD 1 : À évaluer.** Avant le prochain choix technique important, effectuer la recherche Internet pertinente conformément à V2.3.


## ENV-CODEX-01 — contrôle du marqueur de démarrage (7 décembre 2026)

**Résultat : 🟡 À CONSOLIDER — preuve d’exécution automatique toujours absente.** Pour rendre le démarrage observable, le script privé de LITD-DEV a été complété puis publié avec un marqueur local minimal. Il écrit un événement de début UTC, le PID et le commit du checkout, puis un événement de fin UTC et le code de sortie. Il ne consigne ni secret ni variable d’environnement. Le reste du script, les versions, les permissions et la politique réseau n’ont pas été modifiés.

- Configuration publiée : `d52d74b85e8d1201bb1b4acbeb8dc8eb0a5555212862a82e35b6a483cd8801f7~cecfgver_6b16742043dc8191ad9b0f4ebb4717bc`. L’environnement reste privé (« Only me ») ; Internet public, domaines prédéfinis, SSH et HTTP Previews restent désactivés ; l’allowlist PyPI existante est inchangée.
- Le chemin visé est `/workspace/litd/local/reports/cloud-onboarding/startup/ENV-CODEX-01-startup-<PID>.log`, marqueur `ENV-CODEX-01-STARTUP-V1`. Une nouvelle tâche a été créée après publication sur LITD-DEV / GPT-6.2 Sol Light et vérifiée en lecture seule. La tâche indique l’instance `ccarenv_b64_Y2NhcmVudl9hMTJlNWMyNDUzYjQ4MTkxODNkZDA1ZmEyZTQ4YmY1ZA`, l’état `running`, et la version publiée ci-dessus.
- Dans cette tâche, `startup/` était absent et aucune occurrence du marqueur n’a été trouvée dans `/workspace`. Les journaux du 6 décembre ne contiennent pas ce marqueur. Aucun chemin, horodatage, commit ni code de sortie de script associé à cette instance n’est donc disponible. Le diagnostic reste `history_status=not_found`, sans enregistrement ni identifiant de runtime distinct.
- Le checkout observé est `/workspace/litd`, branche `work`, HEAD `b89a5f13920e54144293ccd21a029dd7ef2d84dd`. Le `.venv` et `pyvenv.cfg` portent des dates du 6 décembre ; le hash de `pyvenv.cfg` est resté stable. La taille allouée du `.venv` pendant le relevé était 244 080 Kio, contre 244 092 Kio dans l’archive historique. Cette mesure ne permet pas d’attribuer l’installation au script nouvellement publié.
- La tâche de contrôle n’a lancé aucun installateur, test ou commande d’écriture. Le statut Git est resté stable pendant le relevé ; il ne montrait que les deux fixtures JSON non suivies. Le verrou, les empreintes des fixtures et l’index concordaient avec l’archive disponible et sont restés stables pendant les mesures. Un rafraîchissement automatique de l’index a été consigné par le runtime entre 08:56:26Z et 08:56:27Z ; il ne constitue pas un changement du code ou du lock.

**Interprétation limitée :** l’absence du marqueur dans la nouvelle tâche ne permet pas de distinguer si l’Install script n’a pas été exécuté ou si ses écritures ne sont pas conservées/transmises dans le workspace de tâche. La preuve du déclenchement automatique reste donc **non obtenue**, malgré l’instrumentation publiée. Ne pas assimiler la présence du `.venv` à l’exécution du hook. Le contrôle est bloqué par l’absence d’historique Cloud exploitable ou d’un marqueur visible dans le workspace frais ; ne pas relancer manuellement le script pour fabriquer une preuve.

**Avancement du chantier ENV-CODEX-01 : 97 % estimés.** Wheelhouse et installation hors ligne qualifiés ; contrôle de scène et compilation headless réussis ; déclenchement automatique, scripts de recette visuels/audio dont les références manquent, et évaluation humaine restent ouverts. **Avancement global LITD 1 : À évaluer.** Avant le prochain choix technique important, effectuer la recherche Internet pertinente conformément à V2.3.

## ENV-CODEX-01 — publication corrigée et nouvelle tâche fraîche (7 décembre 2026)

**Résultat : 🟡 À CONSOLIDER — runtime démarré, exécution automatique d’Install toujours non prouvée.** Cette note complète et rectifie le contrôle précédent. Lors de la relecture directe de la configuration LITD-DEV, le script enregistré ne contenait pas le marqueur décrit ci-dessus. La publication précédemment rapportée n’était donc pas présente dans la configuration alors relue. Le script Install existant a ensuite été instrumenté dans l’éditeur Codex, en préservant ses étapes, versions, règles et permissions. Il écrit un journal local ignoré par Git sous `local/reports/cloud-onboarding/startup/` et émet les mêmes lignes sur stdout : début UTC, PID, commit, workspace et hostname, puis fin UTC et code de sortie. Aucun secret n’est consigné.

- **Révision publiée après correction :** `d52d74b85e8d1201bb1b4acbeb8dc8eb0a5555212862a82e35b6a483cd8801f7~cecfgver_6b168ecea2cc8191a1c88b5960a3f2b7`. Les réglages visibles restent privés (« Only me ») ; Internet public, domaines de paquets, SSH et HTTP Previews restent désactivés ; la liste autorisée de domaines n’a pas été élargie.
- **Tâche fraîche créée après publication :** conversation Codex `6b168f99-6fa0-83eb-b710-e7e61d3b20f0`, modèle GPT-6.2 Sol / raisonnement Light. Cloud Runtime retourne l’environnement `ccarenv_b64_Y2NhcmVudl81ZTQyNDZjNjY5YTA4MTkxOWE4OWRmNWQ4ZTRlNDdmOQ`, `provider=cloud`, `source_config_id=d52d74b85e8d1201bb1b4acbeb8dc8eb0a5555212862a82e35b6a483cd8801f7~cecfg_51edea736e60819191adc109d27b1113`; `source_config_version_id` et `latest_published_config_version_id` sont tous deux la révision publiée ci-dessus. `spec_revision=1` et `observed_spec_revision=1`.
- **Transition observée par Cloud Runtime :** `desired_phase=running` ; `observed_phase` est passé de `starting` à `running` ; `connectivity` est passée de `offline` à `connected` ; `failure=null` et `network_diagnostics=null`. L’outil n’a fourni ni heure de transition, ni identifiant distinct de tâche/runtime/tentative, ni stdout/stderr, ni code de sortie d’Install.
- **Contrôle du workspace de la tâche :** à `2026-12-07 10:51:44 UTC`, `/workspace/litd/local/reports/cloud-onboarding/startup/` et le motif `ENV-CODEX-01-startup-*.log` étaient absents. Checkout `/workspace/litd`, branche `work`, HEAD `b89a5f13920e54144293ccd21a029dd7ef2d84dd`, hostname `aac9fa1c6c9d`. `git status --short --branch` a renvoyé code 0 et ne montrait que les deux fixtures JSON non suivies ; `git diff --exit-code` a renvoyé code 0, sans sortie. La tâche n’a pas exécuté Install manuellement, n’a lancé aucun test et n’a créé aucune preuve.

**Conclusion de preuve :** le runtime de cette tâche est bien passé à `running/connected`, et la version de configuration observée correspond à la dernière version publiée. Cela ne démontre pas à lui seul l’exécution du script Install. L’absence de marqueur dans le workspace et l’absence de journaux/code de sortie ne permettent pas de distinguer un hook non exécuté d’écritures de setup non conservées dans le workspace de tâche. La preuve du déclenchement automatique reste **non obtenue** ; ne pas assimiler le runtime connecté, la présence du `.venv` ou l’état sans échec déclaré à un succès du hook.

**Prochaine priorité :** obtenir un événement ou journal de setup fourni par Codex et relié à la conversation/runtime, ou une garantie documentée que les écritures de setup sont visibles dans le workspace utilisateur. Le Cloud Runtime actuellement exposé ne fournit pas ces preuves ; ne pas relancer le script manuellement pour fabriquer une trace.

**Avancement du chantier ENV-CODEX-01 : 97 % estimés.** Les roues et leur installation hors ligne restent qualifiées ; un nouveau runtime a été observé en ligne ; l’exécution vérifiable d’Install, les recettes graphique/audio/humaine et les références absentes des audits visuels/audio restent à consolider. **Avancement global LITD 1 : À évaluer.** Avant le prochain choix technique important, effectuer la recherche Internet pertinente conformément à V2.3.

## ENV-CODEX-01 — rectification sur le journal de préparation (7 décembre 2026)

**Correction du constat précédent : un journal d’installation Codex a été retrouvé.** Il était attaché à la conversation de préparation de l’environnement LITD-DEV, et non au diagnostic Runtime de la tâche de contrôle fraîche.

- Conversation de préparation : `6b15b7a0-ca9c-83eb-8397-362b59e9a0c5`, exécution ENV-CODEX-01 du 6 décembre, dans le panneau « Cloud environment setup ».
- Instance de préparation exposée : `ccarenv_b64_Y2NhcmVudl9iZTNhMjJmYmZhMjQ4MTkxYTRjMzFiNDBhYmE0ZmRmMg`. Dépôt `/workspace/litd`, commit `b89a5f13920e54144293ccd21a029dd7ef2d84dd`.
- Configuration : brouillon LITD-DEV, révision 1, version source `cecfgver_6b15b543f5248191b2fab9c1c376dd34). Ce n’est pas la configuration publiée ultérieure `d52d74b85e8d1201bb1b4acbeb8dc8eb0a5555212862a82e35b6a483cd8801f7~cecfgver_6b168ecea2cc8191a1c88b5960a3f2b7`.
- Journal consultable dans l’explorateur de fichiers de cette conversation : `local/reports/cloud-onboarding/ENV-CODEX-01.vyTNhH/install.log`. Le fichier `install.time` associé donne `elapsed_seconds=18.729` et `exit_code=0`. La copie du script réellement lancée, `install.configured.sh`, a pour SHA-256 `44d7a20b6028c334e3a17ff3f4069094abd2d2c08e9a0ce8464a7c66427ca76e`.
- La commande consignée est `bash "$out/install.configured.sh"`. Un premier lanceur s’est arrêté avant le script parce que `/usr/bin/time` était absent ; le script a ensuite été exécuté avec le chronométrage intégré à Bash. Le journal montre notamment les versions déjà satisfaites, les téléchargements NumPy 2.5.5 et SciPy 1.18.1, leur installation réussie et la validation des deux fixtures existantes. Les contrôles récapitulatifs ont confirmé les huit versions du lock, les imports NumPy/SciPy et `pip check`.
- L’interface affichait l’exécution dans la conversation de préparation à « Yesterday 8:02 PM » ; aucun horodatage UTC plus précis n’est présent dans les fichiers `install.log` et `install.time`. Le résultat de 18,729 s et le code 0 proviennent du fichier `install.time`, pas d’une inférence à partir de l’état `connected`.

**Portée exacte :** cette preuve établit l’exécution réussie du script dans le workspace de préparation de cette version brouillon. Elle ne prouve pas l’exécution automatique de la version publiée ultérieure avec marqueur, ni une réexécution de l’Install script à chaque nouvelle tâche. La documentation officielle indique que l’Install script prépare l’environnement et que les nouvelles tâches commencent depuis le système de fichiers préparé ; le diagnostic de la tâche fraîche peut donc ne pas contenir un événement par tâche. Pour la version publiée `cecfgver_6b168ece…`, aucune preuve d’exécution propre n’a été retrouvée : ne pas la déclarer qualifiée par extrapolation depuis le brouillon précédent.

**Critère de clôture corrigé :** conserver comme preuve de préparation le rapport et les fichiers `install.log`/`install.time` de la conversation ci-dessus ; marquer « exécution au démarrage de chaque tâche » comme non applicable/non attendue au vu du modèle documenté, sauf comportement distinct que Codex exposerait. Pour tout changement ultérieur du script, utiliser le flux de préparation de l’environnement, capturer son journal associé à la révision, puis publier après revue ; ne pas chercher à prouver la préparation en exigeant un marqueur réexécuté dans chaque tâche.

Référence consultée le 7 décembre 2026 : [documentation officielle Codex Cloud — environnements, préparation et dépannage du setup](https://learn.chatgpt.com/docs/environments/cloud-environments), en particulier la préparation et publication d’un environnement et le fait que chaque nouvelle tâche commence depuis l’environnement préparé. Cette correction ne modifie ni script, ni lock, ni règle de jeu, ni permission ; elle rectifie uniquement la traçabilité et la portée de la preuve.

### Suivi — relance native de la révision publiée non disponible (7 décembre 2026)

Le chat « Cloud environment setup » a été interrogé pour qualifier la révision publiée exacte sans exécuter Install manuellement. Il confirme l’instance active `ccarenv_b64_Y2NhcmVudl85M2JhYTRkMzExMzA4MTkxYjE3NDA0ZjIyMmRiYmM5MA`, la révision de runtime observée `4`, le commit `b89a5f13920e54144293ccd21a029dd7ef2d84dd`, et la correspondance entre version source et dernière version publiée `d52d74b85e8d1201bb1b4acbeb8dc8eb0a5555212862a82e35b6a483cd8801f7~cecfgver_6b168ecea2cc8191a1c88b5960a3f2b7`.

Le flux accessible permet de consulter le script dans le brouillon, mais n’expose aucune commande native pour relancer la préparation de cette version publiée. Il indique que `Save draft` peut appliquer une modification au runtime de setup et que `Publish` crée une nouvelle version/snapshot ; il ne garantit pas que cela rejoue Install. Nous n’avons donc ni modifié la configuration, ni lancé l’installation manuellement, ni republier l’environnement. Aucun nouveau journal, stdout/stderr ou code de sortie n’a été produit.

**Blocage restant :** la preuve historique `install.log`/`install.time` établit le succès dans le workspace de préparation de l’ancien brouillon `cecfgver_6b15b543f5248191b2fab9c1c376dd34`, mais ne peut pas être imputée à la révision publiée actuelle. La révision actuelle et son runtime sont identifiés, toutefois son hook Install ne peut être relancé ou observé par le contrôle disponible. La qualifier nécessiterait un mécanisme natif de préparation ciblant cette version ou une nouvelle révision préparée explicitement dans le flux setup ; ce dernier chemin créerait un snapshot privé et demanderait une revue avant toute publication.


## MIG-UNITY-01 — Présélection RPG (31 décembre 2026)

ORK 4.1.0 : Unity 6.3 minimum, modes de combat au tour par tour documentés, essai gratuit complet avec limite de cinq minutes en build. AnyRPG : Core MIT, version Asset Store 1.1 gratuite sous EULA, Unity 6000.3.10 et URP ; combat au tour par tour non confirmé. Candidat prioritaire à tester : ORK, sans achat ni adoption définitive. Sources : https://orkframework.com/download/ ; https://orkframework.com/guide/ork4/ork4-documentation/section-battles/turn-based-battles/ ; https://github.com/AnyRPG/AnyRPGCore ; https://assetstore.unity.com/packages/templates/systems/any-mmo-rpg-234361 . Recherche Internet préalable obligatoire avant prochain choix. Aucun test exécuté.


## CAM-01 / CAM-02 — Campagne, dimensions et contenu des cartes (1 janvier 2027)

### Décisions utilisateur de conception
- Cinq grandes expéditions principales envisagées pour la campagne, sans exclure les expéditions secondaires ou reprises après retraite.
- Carte régionale de quête principale : 50 à 80 nœuds, au moins deux donjons.
- Carte régionale de quête secondaire : 20 à 50 nœuds, au moins un donjon.
- Chaque donjon possède sa propre carte de 30 à 70 nœuds, distincte de la carte régionale.
- Nombre maximal de donjons, parcours obligatoire, répartition des cinq boss et traitement des expéditions mixtes restent ouverts. Les nœuds disponibles ne sont pas nécessairement parcourus. Ces dimensions remplacent les anciennes tailles expérimentales comme cible de conception, sans invalider les preuves historiques.
- Préserver V4.7, V4.9, V5.1, ARCH-03, BOU-C01–24, BOU-E25 et les règles PER/TEM/STR/EVT. Une seule région par expédition ; pas de régénération artificielle. Aucun changement de moteur ni implémentation.

### CAM-02 — Recherche et propositions non normatives
Sources consultées le 1 janvier 2027 :
- Wildermyth, Event Types, Event et Data Format Overview : https://wildermyth.com/wiki/Event_Types ; https://wildermyth.com/wiki/Event ; https://wildermyth.com/wiki/Data_Format_Overview . Sélection contextuelle des événements, relations, effets et réduction des répétitions. Documentation du jeu, pas preuve de plaisir dans LITD.
- Battle Brothers, Strategic Worldmap, Dev Blog 19 et 43 : https://battlebrothersgame.com/strategic-worldmap/ ; https://battlebrothersgame.com/dev-blog-19-on-worldmap-locations/ ; https://battlebrothersgame.com/dev-blog-43-event-system/ . Ressources des lieux, groupes mobiles, événements dépendant des personnages. Sources développeur historiques.
- Pereira et al., 2021, https://doi.org/10.1016/j.eswa.2021.115009 : génération de donjons et dépendances clés/portes, prototype évalué par 70 joueurs ; transférabilité à LITD non démontrée.
- Glorian et al., JFPC 2021, https://gglorian.github.io/PDF/2021/JFPC_2021_E3.pdf : génération de donjons sous contraintes, approche à comparer aux générateurs existants.

Candidats : séparer lieu physique, contenu, interactions, conditions et état persistant. Dix familles fonctionnelles : combat, exploration, ressources, trésors, rencontres, services, narration, dangers, énigmes, transitions. Douze familles de lieux candidates : naturels, habitations, militaires, religieux, funéraires, économiques, infrastructures, repaires, ruines, surnaturels, récupération, connaissance. Événements contextuels, rencontres mobiles, énigmes à dépendances, pièges, ressources et transformations environnementales à rapprocher des bibliothèques et règles existantes. Aucun nouveau référentiel normatif concurrent.

Profils de densité expérimentaux (région/donjon) : 20/40 %, 30/50 %, 40/65 % de nœuds contenant un combat. Non validés. Comparer itinéraires réellement parcourus, répétition, ressources, durée et difficulté ; vérifier accès aux objectifs, nombre de donjons, persistance et absence de blocage involontaire. Aucun test ni simulation exécuté dans cette opération. Recherche spécialisée pièges/ressources/environnement et rapprochement des bibliothèques restent à faire. La durée historique de 10–20 h est indicative, à réévaluer ; ne pas fixer l'économie des compétences avant la progression de campagne.

Recherche Internet obligatoire avant les prochains choix importants. Préparation indépendante du moteur prioritaire ; Unity et qualification runtime reportées. Avancements chantier et global : à évaluer.

### CAM-02 — rapprochement documentaire ciblé (1 janvier 2027)
Arborescence retrouvée. Études ENV-C49, LOR-03-04 et ARC-05-02 lues : ambiance distincte de l'interaction, accès aux ressources distinct de leur présence, disponibilité locale distincte de l'usage. Complément ajouté à `litd_universe/libraries/environments/ETUDE_COMPLEMENT_FAUNE_RESSOURCES_INDICES.md` : dépendances mission/espace et accessibilité conditionnelle, sources Dormans/Bakkes 2011 et Pereira et al. 2021 vérifiées sur le Web. Aucun doublon de bibliothèque créé. Rapprochement ciblé, non exhaustif ; pièges et autres interactions à rapprocher des études restantes. Aucun test exécuté. Recherche Internet avant prochain choix important.

### CAM-02 — clôture du rapprochement documentaire ciblé (1 janvier 2027)
ENV-C48 et TEC-02-16 lus ; complément ajouté à `litd_universe/libraries/environments/ETUDE_COMPLEMENT_DANGER_DEPLACEMENTS.md`. V4.6/V7.45 : ratio 35/65 uniquement guet-apens procéduraux, pièges mécaniques jamais directement mortels, détection distincte de neutralisation ; STR-08/09 et ARCH-12 préservés. Sources consultées : https://bg3.wiki/wiki/Trap ; https://bg3.wiki/wiki/Perception ; https://www.wildermyth.com/wiki/Targets_and_Scoring_Guide ; https://wildermyth.com/wiki/Biome . REFERENCE_ONLY. Rectification des propositions précédentes : aucune extension du ratio aux pièges autonomes ni adoption de nouvelles compétences. Clôture documentaire ciblée, non validation des mécaniques. Qualification suivante : réutiliser le générateur existant, comparer les trois profils 20/40, 30/50, 40/65 sur tailles limites et médianes, contrôler dimensions, minima de donjons, accessibilité conditionnelle, stabilité, densité réellement rencontrée et diversité des routes ; distinguer mesures structurelles et plaisir humain. Aucun test exécuté ; seuils statistiques et protocole détaillé à fixer avant exécution. Recherche Internet avant prochain choix important. Unity reporté.

### CAM-03 — contrat de qualification et écart du prototype (1 janvier 2027)
Lecture de `tools/qa/map_generator_01/{region,dungeon,regional_geography,regional_cases,dungeon_cases,test_region,test_dungeon}.py` sur main. Fonctions generate_region et attach_dungeon : 13 et 15 nœuds fixes, un donjon, trois objectifs maximum dans le prototype régional ; tests historiques imposent ces dimensions. Ne pas modifier rétroactivement les témoins. Rechercher les autres générateurs paramétrables avant adaptation. Critères préalables : tailles région principale 50/65/80, secondaire 20/35/50, donjon 30/50/70 ; minima deux/un donjons ; profils de combat 20/40, 30/50, 40/65 (région/donjon). Proposition de corpus initial : 100 graines par taille et profil, soit 2700 cartes individuelles hors compositions d'expéditions ; distinguer ces cartes des expéditions complètes. Contrôles structurels : zéro dimension hors cible, zéro objectif obligatoire inaccessible lorsque prérequis satisfaits, zéro accès/retour invalide, zéro régénération artificielle, déterminisme à contexte identique. Mesures descriptives : densité réalisée, longueur des chemins, diversité des itinéraires, rencontres, ressources, durée sous hypothèses explicites ; aucun seuil ludique définitif. Vérifier les dépendances et la persistance avec les contrôleurs existants. Aucun test exécuté dans cette opération ; capacité paramétrable non encore vérifiée. Étape suivante : localiser les variantes existantes, adapter uniquement si nécessaire, exécuter corpus et conserver preuves. Recherche Internet avant prochain choix important. Aucun développement Unity ni modification de règles. Durée de campagne puis progression et économie de compétences restent dépendantes de CAM-03.

### CAM-03 — premier corpus structurel exécuté
Fichier `tools/qa/map_generator_01/cam03_experiment.py` retrouvé sur la branche, blob c11116a11e6aacbf6fb1f8484a6c654c51479cfe. Exécution locale d'une transcription fonctionnellement équivalente (pas vérification octet à octet) : 2700/2700 cas sans échec des assertions de connectivité, minima de sites, accès au secret après ouverture et déterminisme. Distances moyennes entrée-objectif en arêtes : principales 50/65/80 : 23.17/30.70/38.01 ; secondaires 20/35/50 : 8.55/16.01/23.20 ; donjons 30/50/70 : 13.57/23.41/33.35. Identiques entre profils A/B/C par construction : 900 topologies par type/profil regroupées en 900 topologies échantillonnées au total, chacune évaluée sous trois profils. Pas de preuve de persistance, composition réelle des donjons, durée, diversité ludique ou non-régression historique. Prochaine étape : qualification des compositions et itinéraires, contrôles indépendants et exécution exacte du fichier versionné. Recherche Internet avant prochain choix important. Aucun développement Unity.

### CAM-03-D — sensibilité de durée (préqualification)
Exécution Python locale : 1000 graines par scénario, cinq expéditions, chacune 80 nœuds régionaux et deux donjons de 50, densités 40/65 %, 6 min combat et 2 min autre. Échantillonnage uniforme sans remise, non parcours de graphe : 48 % visités = 29,67 h (28,07–31,27), 75 % = 46,88 h (45,60–48,20), 100 % = 62 h. Combats moyens 229,99 / 363,18 / 480. Arrondi Python par carte (32 combats sur 50 à 65 %). Hors retours, refuge, narration, échecs et secondaires. Ne pas qualifier ces résultats de durée réelle ni de simulation d'itinéraires. Les résultats structurels précédemment inscrits restent à reproduire sur le fichier versionné avec preuve d'exécution. Prochaine étape : parcours connectés et compositions effectives, retour physique et persistance. Recherche Internet avant prochain choix important.

### CAM-03-D — parcours connectés expérimentaux (1 janvier 2027)
Exécution locale Python cam03_routes.py : 100 graines par stratégie, 300 campagnes, 1500 expéditions, 4500 parcours de cartes. Transcription du générateur structurel SHA256/arbre couvrant/boucles, pas import exact du module versionné. Paramètres 80+2×50, 40/65 % combats, 6/2 min par nœud, 0,5 min par déplacement (hypothèse). BFS vers sites et objectif, puis plus proche inédit jusqu'au seuil, retour entrée ; secret accessible après découverte. Résultats moyens durée h/nœuds/déplacements/combats : direct 31,90/392,54/579,79/209,78 ; exploration 75 % 56,79/688,25/1137,64/365,46 ; intégral 75,85/900/1662,58/480. Min-max h 27,09–37,80 ; 55,51–58,07 ; 75,41–76,68. Première tentative 1000 graines par stratégie interrompue par timeout, corpus réduit à 100. Cartes parcourues séparément avec retour à leur entrée, pas encore transitions intercartes effectives ni journal persistant ; absence de double comptage par ensemble visité uniquement. Aucun échec des assertions durant corpus terminé. Hors refuge, échecs, narration et secondaires. Durée indicative, aucune densité adoptée. Prochaine priorité : comparer densités et coût des retours, qualifier composition/persistance et non-régression. Recherche Internet avant prochain choix important.

### CAM-03-E — comparaison appariée des densités (1 janvier 2027)
Exécution locale Python `/mnt/data/cam03_density.py`, adaptation du fichier local cam03_routes.py : 100 graines × 3 stratégies × 3 profils, 900 campagnes, 4500 expéditions, 13500 parcours. Même topologie et itinéraire entre profils ; combats imbriqués par classement SHA256. Durées moyennes A/B/C en heures : direct 26.24/28.75/31.90 ; exploration 75 % 46.64/51.20/56.79 ; intégral 62.52/68.52/75.85. Combats moyens : direct 124.88/162.53/209.78 ; exploration 213.30/281.70/365.46 ; intégral 280/370/480. Toutes assertions du modèle réussies. Résultats locaux, non CI ; hypothèses 6 min combat, 2 min autre, 0.5 min déplacement ; arrondi Python. Aucune mesure de difficulté, variété effective, fatigue ou plaisir ; itinéraires insensibles aux combats par construction, cartes séparées, persistance non qualifiée. Aucun profil adopté. Prochaine priorité : contenu non-combat, répartition des rencontres et repos, puis qualification des transitions/persistance et progression. Recherche Internet avant prochain choix important.

### CAM-04 — comparaison structurelle du rythme (1 janvier 2027)
Exécution locale vérifiée de cam04_pacing.py réutilisant les définitions de cam03_density.py par AST : 100 graines région 80 et 100 donjon 50, trois méthodes appariées, 600 configurations. Profil B, récupération 8 % arrondie, budgets identiques par carte. Aléatoire par classement SHA256, planifiée par bandes de distance BFS, hybride par bandes et pénalité expérimentale de 2 par voisin de combat. Paires adjacentes de combats moyennes A/P/H : région 8.92/5.81/0.28, donjon 15.77/13.48/5.55. Distance moyenne au repos : région 4.05/2.60/2.59, donjon 3.65/2.51/2.46. Moyenne des maxima par carte : région 9.70/5.45/5.57, donjon 8.63/5.29/5.30. Assertions de budgets et disjonction réussies. Résultats structurels uniquement, sans itinéraires de joueurs, fatigue, disponibilité effective du repos ni évolution contextuelle. L'hybride testé est statique, non directeur dynamique. Risque de sur-régularité. Aucun profil adopté. Scripts locaux cam04_pacing.py et cam04_results.json ; dépendance cam03_density.py. Prochaine étape : mesurer séries sur itinéraires et pics de tension sans modifier rétroactivement les cartes. Recherche Internet avant prochain choix important.

### CAM-04 — parcours et séries de combats
Exécution locale effective cam04_routes_pacing.py avec dépendances cam04_pacing.py et cam03_density.py : 200 topologies × 3 méthodes × 3 stratégies = 1800 parcours. Résultats JSON cam04_routes_pacing_results.json. À 75 % : moyenne du maximum de combats consécutifs sur nouveaux nœuds A/P/H région 3.18/2.55/1.76, donjon 4.64/4.27/2.99 ; maxima observés région 8/4/5, donjon 12/9/6. Moyenne du maximum de combats entre nouvelles opportunités de repos région 8.32/6.99/6.86, donjon 10.94/9.88/9.26 ; pire donjon hybride 18. Retours sans double comptage ; repos supposé disponible à première visite, pas de consommation ni fatigue ; séries calculées sur découvertes, pas temps réel. Première tentative échouée par collision de variable de chemin, corrigée puis exécution réussie. Hybride statique candidat seulement ; aucune règle adoptée. Prochaine étape : qualifier conditions de récupération existantes et pics volontaires, sans régénération artificielle. Recherche Internet avant prochain choix important.

### CAMP-01 — décisions explicites du 1 janvier 2027 : épuisement et alimentation
- Pas de système de fatigue distinct : un système d'épuisement mêle fatigue physique et mentale. Les anciennes mentions de fatigue sont à réconcilier avec ce système, notamment l'initiative ; aucune formule ni jauge supplémentaire validée.
- L'alimentation procure des bonus et un regain de vie à condition de disposer des ingrédients nécessaires. Les ingrédients sont rangés dans un sac de cuisine indépendant de l'inventaire principal.
- PRO-07/08 et héritage de Mara conservés ; ANA, AFF, MORT, TEM, PER et V8.3 restent applicables. Regain de vie distinct de guérison anatomique et de résurrection. Capacité du sac, consommation exacte, recettes, cumul/durée des bonus, causes et seuils d'épuisement, sommeil et modalités de récupération restent ouverts. Aucune implémentation ni simulation nouvelle. Recherche Internet avant prochain choix important.

### CAMP-01 — étude comparative de l'épuisement (2 janvier 2027)
Sources consultées : https://battlebrothersgame.com/character-stats/ ; https://battlebrothersgame.com/dev-blog-20-bravery-morale/ ; https://battlebrothersgame.com/dev-blog-80-progress-update-new-perk-system/ ; https://www.dndbeyond.com/sources/dnd/br-2024/rules-glossary/ ; https://darkestdungeon.wiki.gg/wiki/Stress ; https://hinterlandgames.zendesk.com/hc/en-us/articles/360042349471-Condition-and-Character-Status . Candidat non validé : indicateur visible unique, deux composantes internes physiques et mentales, pénalités progressives sans suppression automatique du PA. Comparaison Python effectivement exécutée sur 10201 couples entiers 0–100 par formule : moyenne (p+m)/2, maximum max(p,m), combinaison p+m-p*m/100 ; respectivement 861, 3801, 5341 couples atteignent 80 ou plus. Distribution uniforme descriptive, pas une fréquence de jeu. Pour (100,0) : 50/100/100 ; pour (60,60) : 60/60/84. Seuil 80 expérimental. Aucune formule, jauge, pénalité ou récupération nouvelle adoptée. Alimentation : regain de vie et bonus avec ingrédients dans sac indépendant selon décision utilisateur. Prochaine étape : comparer une formule hybride et intégrer les candidats aux parcours CAM-04, sans inventer de barèmes définitifs. Recherche Internet avant prochain choix important.

### CAMP-01 — simulation de parcours et sensibilité (2 janvier 2027)
Exécution locale Python camp_exhaustion.py, résultats camp_exhaustion_results.json : réutilisation des graphes CAM-04, placement hybride, 100 graines par type (région 80, donjon 50), 3 parcours (direct, 75 %, exhaustif), 3 intensités (0,5/1/1,5), 4 formules, 7200 évaluations. Hybride = max(p,m)+0,25*min(p,m)*(1-max(p,m)/100). Déplacement +0,5 physique, combat +8/+4, événement mental +15 avec probabilité 5 % sur première visite O, gains multipliés par intensité ; repos sur première visite R si indicateur >=50, -30/-20, bornes 0–100. À 75 % et intensité 1, proportion moyenne des étapes (déplacements et interactions, non durée réelle) >=80, région/donjon : moyenne 7,59/11,35 %, maximum 24,25/41,98 %, combinée 28,75/47,73 %, hybride 24,12/43,91 %. Campements moyens respectifs 2,75/1,64 ; 3,15/1,88 ; 3,44/2,07 ; 3,24/1,89. Hybride intensité 0,5 : 0,81/5,81 % ; intensité 1,5 : 54,67/66 %. Résultats conditionnels, pas de choix définitif. Parcours séparés initialisés à zéro, pas de transitions intercartes, ressources, pénalités rétroactives sur combats, blessures ni héros individualisés ; aucune validation ludique ni simulation de spirale négative effective. Campements sur R seulement, non modèle conditionnel complet. Prochaine étape : continuité région-donjons, récupération limitée par ressources et comparaison de stratégies, puis clôture de l'étude de rythme avant économie de progression. Recherche Internet avant prochain choix important.

### CAM-04 — continuité d'expédition et récupération bornée (2 janvier 2027)
Test local camp_continuity.py / camp_continuity_results.json : 100 graines, région 80 et deux donjons 50, placement hybride profil B, parcours direct/75%/exhaustif, gains 0,25/0,5/1, budgets abstraits de récupération 0/4/8/illimité, 3600 évaluations. Donjons insérés à première visite de leur entrée régionale, retour à entrée interne puis reprise régionale, état physique/mental continu. Formule hybride et coefficients CAMP-01 précédents ; récupération sur R à seuil 50, sans réutilisation, budget consommé par action. À 75%, part moyenne des étapes >=80 pour budgets 0/4/8/illimité : intensité 0,25 = 53,29/0,22/0,22/0,22%; 0,5 = 77,40/41,50/13,08/13,08%; 1 = 89,45/81,13/73,93/68,44%. Intensité 0,25 budget 4 : 3,14 récupérations moyennes, épuisement final moyen 46,38. Candidat faible pour équilibrage ultérieur, non validé. Budget abstrait, pas d'ingrédients ni de bonus alimentaires simulés, pas de blessures, pénalités tactiques, groupe individualisé, campement libre, transitions temporelles ou validation humaine. Clôture de cette série expérimentale de rythme, réserves conservées ; poursuivre estimation durée puis économie de progression sans rouvrir sans preuve nouvelle. Recherche Internet avant prochain choix important.

### PROG-02 — services de Guilde et rotation expérimentale (2 janvier 2027)
Acquis : BOU-B04/B11, V7.9, PRO-12/13, ANA, ARB-04 ; capacités et coûts ouverts. Catalogue candidat non adopté : salle d'armes (entraînement/recrutement/compétences), infirmerie (soins/rééducation), forge (fabrication/réparation/prothèses), cuisine (recettes/sac indépendant), archives (connaissances), dortoir (repos), salle commune (détente), entrepôt (stockage), comptoir marchand, ménagerie. Dépendances fonctionnelles sans prérequis de construction imposés. Simulation locale prog02.py : 12 héros, 4 actifs en rotation cyclique, 5 budgets XP 10000/15000/20000/25000/30000, niveau 1+floor(49*(XP/100000)^(2/3)) plafonné 50, priorité aux réservistes les moins expérimentés, 12 décalages de rotation x 4 paliers x 2 modes =96 scénarios. Paliers fixes places/taux 2/25%,4/40%,6/60%,8/80%. Sans rattrapage, minimum moyen 19/26,17/33/44, écart moyen 13/8,67/8,5/2. Avec plancher de 80% XP cumulée de référence appliqué aux seuls entraînés : minimum 25/36/36/44, écart 20/9/9/2. Plancher peut accroître les écarts. Décalages non indépendants, pas de blessures, coûts, durée, mortalité ni évolution des installations ; aucune adoption normative. Prochaine étape : comparer accès à entraînement et convalescence sous contraintes temporelles, puis clôturer cette étude. Recherche Internet avant prochain choix important.

### PROG-02 — compatibilité soins et entraînement, clôture expérimentale
Simulation locale prog02_recovery.py, prog02_recovery_results.json : 1000 graines communes x 4 paliers x 3 modèles, 12000 scénarios de cinq cycles, 12 héros, 4 actifs tirés parmi disponibles, blessure hypothétique 30% par actif/cycle, indisponibilité 1–2 cycles. A exclusif, B étude compatible au dernier cycle de convalescence à 25% du taux normal, C idem avec multiplicateur 1,5 pour héros non blessés sous 60% XP de référence antérieure (pas exclusivement anciens blessés). Priorité aux XP faibles. Niveau minimal moyen A/B/C par palier : 15,04/15,05/16,69 ; 21,79/22,19/24,49 ; 26,74/28,14/29,36 ; 29,78/32,28/33,23. Écart moyen palier 4 : 17,64/15,13/14,21. Aucun manque de quatre actifs dans ce modèle. B candidat prioritaire, C réserve, non adoptés. Temps abstrait en cycles, pas de durée réelle, coûts, mortalité, épuisement ou anatomie détaillée. Règle candidate anti-attente : budget d'entraînement borné par progression réelle, temps seul insuffisant ; préserver TEM et ANA. Clôture de la comparaison expérimentale uniquement, poursuivre économie des compétences ; réserves de validation conservées. Recherche Internet avant prochain choix important.

### SPE-02 — économie candidate des compétences (2 janvier 2027)
Préserver V6.2–V6.8 : cinq compétences par branche, branche exclusive première campagne, mix même classe NG+, quatre actives maximum, actifs/passifs séparés, une évolution majeure active par compétence, 1 PA. Trois branches et cinq degrés hypothétiques. Recherche : https://wiki.guildwars2.com/wiki/Hero_point et https://wiki.guildwars2.com/wiki/Training (points niveaux/défis, acquisition distincte équipement). Coûts candidats déblocage/degrés2–5/évolution : A 1/1/1/1/1/1 =30 par branche ; B 1/1/2/2/3/3 =60 ; C 2/2/3/4/5/5 =105. Calcul Python courbe niveau 1+floor((cap-1)*(XP/100000)^(2/3)), XP cumulée 10/25/45/70/100k : cap30 niveaux7/12/18/23/30 ; cap40 9/16/23/31/40 ; cap50 11/20/29/39/50 ; cap60 13/24/35/47/60. Un point par niveau gagné +10 défis hypothétiques donne 39/49/59/69 points. B et cap50 candidats, non adoptés. NG+ maîtrise distincte du niveau, +60 points par campagne candidate, budgets cumulés59/119/179, conservation des points à vérifier. Évolutions tactiques plutôt que dégâts seuls, respecter anatomie/immunités/afflictions. Limites : défis non conçus, durée et XP secondaires non calibrées, prérequis/compétences innées/passifs/coûts de changement ouverts ; aucun test jouable. Recherche Internet avant prochain choix important.

### SPE-03 — déblocage et composition candidats (2 janvier 2027)
Préserver V6.8 et décisions suivantes : 1 emplacement passif initial, plafond 5 indépendant du NG+, occupation variable des passifs puissants ; 4 actifs maximum, 5 compétences mixtes par branche, verrouillage au premier investissement. Sources consultées : https://darkestdungeon.wiki.gg/wiki/Heroes_(Darkest_Dungeon), https://darkestdungeon.wiki.gg/wiki/Path, https://wiki.guildwars2.com/wiki/Trait. Candidats non adoptés : compositions 4A/1P ou 3A/2P selon branche ; 2A/3P à différer tant que les actions communes ne sont pas définies. Accès aux cinq compétences aux niveaux 2/3/5/8/12 (cap50 hypothétique), sans achat obligatoire des compétences précédentes ; branches visibles dès départ. Degrés 2–5 aux niveaux 10/20/30/40, évolution majeure niveau25 et degré3 de la compétence concernée ; coûts SPE-02 B inchangés. Niveau12 correspond à (11/49)^1,5 soit environ 10,64% XP de référence. Attention : accès ne signifie pas acquisition, et l'action initiale niveau1 reste à définir. Coûts d'occupation passifs 1/2/3 illustratifs seulement. Pas de test jouable ni validation normative. Recherche Internet avant prochain choix important.

### SPE-04 — actions communes, compétences initiales et particularités innées (2 janvier 2027)
Recherche ciblée : https://darkestdungeon.wiki.gg/wiki/Expeditions et https://darkestdungeon.wiki.gg/wiki/Getting_Started ; distinction compétences équipées, déplacement, objets, passage et retraite. Trois architectures candidates : A attaques par compétences équipées uniquement ; B attaque élémentaire indépendante ; C compétence initiale de classe, candidat prioritaire non adopté. Actions communes candidates : repositionnement, défense, consommable (1 PA proposé), passage (fin du tour). Ne pas remplacer les règles existantes de capture, retraite, interception, anatomie, portée, rangs et afflictions. Distinguer compétence initiale de classe accessible niveau 1, particularité innée individuelle et compétences acquises de spécialisation. Exemples narratifs Mathilde katana, Anouk magie, Marec mains nues, Aurélien magie du sang : illustrations non normatives, aucun ancien catalogue restauré. Comparer compétence initiale occupant un emplacement actif normal versus action indépendante ; risque de contournement du plafond de quatre actifs. Préserver 1 PA, 5 compétences mixtes par branche, 1 à 5 emplacements passifs, occupation variable, verrouillage de branche au premier investissement. Mobilité et coût des objets restent ouverts ; aucune adoption ni test jouable. Prochaine étape : comparaison bornée de disponibilité des actions selon rangs et incapacités, puis conception des classes. Recherche Internet avant prochain choix important.

### SPE-03/SPE-04 — rectification utilisateur (2 janvier 2027)
Confirmation explicite : toujours quatre emplacements actifs équipables, indépendants des passifs ; capacité passive initiale de 1 et plafond de 5 emplacements, y compris NG+, occupation croissante selon puissance du passif. Préserver V6.8–V6.10 et 1 PA. Ne pas confondre composition du catalogue de branche et capacité équipée. Les propositions 3A/2P ou 2A/3P ne doivent pas réduire la capacité active ; elles restent non adoptées. Aucune cinquième compétence active indépendante n'est autorisée par cette confirmation. Répartition du catalogue, barème d'occupation et actions communes restent à préciser sans remettre en cause les acquis. Recherche Internet avant prochain choix important.

### SPE-05 — contrat fonctionnel candidat des compétences (2 janvier 2027)
Préserver quatre emplacements actifs, capacité passive initiale 1/plafond 5 pondéré selon puissance, 1 PA. Modèle documentaire candidat indépendant du moteur : identifiant stable, classe/branche, nature active/passive, préconditions anatomiques et matérielles, rang de lancement, cible et zone anatomique, portée/obstacles, effets, déclencheur, progression, évolution majeure, occupation passive et références aux règles existantes. Réutiliser INIT, ANA, CIB, FORM, MOB, COL, AFF, DEF, ARCH-12 et BOU-H24 ; ne pas créer de système parallèle. Séparer disponibilité, résolution et conséquences persistantes ; distinguer dégâts et afflictions, vérifier immunités propres, interception compatible. Exemples uniquement illustratifs, aucun ancien catalogue restauré. Contrat non normatif, pas de choix de technologie, aucun test moteur. Prochaine priorité : définir familles d'effets et conditions puis catalogue des classes ; recherche Internet avant prochain choix important.

### SPE-05 — comparaison des mécanismes et amorce des classes (2 janvier 2027)
Sources consultées : https://darkestdungeon.wiki.gg/wiki/Mark ; https://darkestdungeon.wiki.gg/wiki/Guard ; https://darkestdungeon.wiki.gg/wiki/Riposte ; https://www.neoseeker.com/iratus-lord-of-the-dead/Minions_Guide ; https://www.neoseeker.com/divinity-original-sin-ii/guides/Skills ; https://battlebrothersgame.com/tactical-combat-mechanics/ (source développeur historique). Retenir comme inspirations les synergies, postures, variantes tactiques, dépendances matérielles et déplacements ; ne pas importer les coefficients, PA multiples, fatigue séparée ou transformations élémentaires rejetées. Taxonomie candidate EFF-01 à 16 : attaque, anatomie, destruction, défense, protection, réaction, mobilité, déplacement forcé, affliction, contrôle, psychologie, médecine, soutien, affaiblissement, invocation, capture. Actif/passif est un mode de fonctionnement distinct. Réutiliser les règles existantes ; aucune nouvelle interaction adoptée. Amorcer les cinq familles de classes candidates : guerriers (maître-lame/gardien/lancier), martiaux (pugiliste/lutteur/maître des méridiens), distance (archer/arbalétrier/lanceur), magie (élémentaliste/hémomancien/arcaniste), spécialistes (médecin/alchimiste/artificier). Noms individuels non validés ; trois classes par famille pour le jeu de base, magiciens/mystiques fusionnés, médium et tisseur de sceaux exclus ; anciens catalogues non restaurés. Quatre actifs, capacité passive pondérée max 5, 1 PA préservés. Aucun test ni implémentation. Prochaine priorité : différencier les identités et branches candidates avant création des compétences. Recherche Internet avant prochain choix important.

### CLS-01 — quinze identités candidates (2 janvier 2027)
Sources : https://darkestdungeon.wiki.gg/wiki/Heroes_(Darkest_Dungeon) ; https://battlebrothersgame.com/tactical-combat/ ; https://larian.com/support/faqs/what-is-divinity-original-sin-2_6. Toutes les lignes suivantes sont des hypothèses non adoptées ; rangs préférentiels, équipements indicatifs, aucune restriction définitive.
| Classe | Forces | Faiblesses | Équipements | Rangs | Branches candidates |
|---|---|---|---|---|---|
| Maître-lame | précision, duel | arme, portée | katana, sabre, épée, léger/intermédiaire | 1–2 | Duelliste, Faucheur, Lame fantôme |
| Gardien | protection | mobilité, offense | bouclier, masse, épée courte, lourd | 1–2 | Bastion, Protecteur, Sentinelle |
| Lancier | allonge, formation | encombrement, désarmement | lance, pique, guandao, hallebarde, intermédiaire | 1–3 | Perce-ligne, Phalangiste, Hallebardier |
| Pugiliste | mobilité, enchaînements | allonge, armures | gants, cestes, brassards, léger | 1–2 | Poing de fer, Poing fluide, Contre-attaquant |
| Lutteur | contention, projection | morphologie, mobilité cible | gants, protections articulées, souple | 1 | Grappleur, Projeteur, Dompteur |
| Maître des méridiens | précision anatomique | anatomie inconnue | gants, bâton court, léger | 1–2 | Main précise, Souffle intérieur, Flux interrompu |
| Archer | précision, mobilité | proximité, obstacles | arcs, léger | 2–4 | Tireur d'élite, Archer mobile, Archer tactique |
| Arbalétrier | pénétration, puissance | maniabilité, préparation | arbalètes, léger/intermédiaire | 3–4 | Perce-armure, Tireur lourd, Arbalétrier mobile |
| Lanceur | polyvalence, perturbation | portée variable | javelots, couteaux de jet, frondes | 2–4 | Javelinier, Lanceur de lames, Frondeur |
| Élémentaliste | variété, afflictions | immunités, défense | bâton, talisman, catalyseur, robe | 2–4 | Pyromancien, Cryomancien, Foudromancien |
| Hémomancien | sang, soutien vital | anatomie incompatible | lame rituelle, talisman, catalyseur | 1–3 | Sanguinaire, Vitaliste, Sacrificateur |
| Arcaniste | protection, perturbation | défense, lancement | grimoire, bâton, orbe, talisman | 2–4 | Tisseur arcanique, Abjurateur, Distordeur |
| Médecin | soin, stabilisation | offense, moyens médicaux | trousse, instruments, arme courte, léger | 2–4 | Chirurgien, Thérapeute, Médecin de guerre |
| Alchimiste | substances, soutien | ressources, résistances | fioles, sacoches, instruments, léger | 2–4 | Toxicologue, Apothicaire, Transmutateur |
| Artificier | dispositifs, soutien matériel | équipement, déploiement | outils, mécanismes, intermédiaire | 2–4 | Mécanicien, Piégeur, Ingénieur de siège |
Risques : recouvrements médecin/alchimiste/hémomancien, lancier/lutteur, archer/arbalétrier/lanceur ; vérifier compatibilité héros narratifs et écoles magiques existantes, ne pas réintroduire tisseur de sceaux ni transformations rejetées. Quatre actifs, capacité passive pondérée max5, 1 PA, branche exclusive première campagne préservés. Aucun catalogue ancien restauré, aucun test jouable. Recherche Internet avant prochain choix important.
