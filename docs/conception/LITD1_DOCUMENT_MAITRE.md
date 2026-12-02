Warning: truncated output (original token count: 103146)
Total output lines: 4180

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
- La mort des quatre combattants engagés dans une expédition termine définitivement la campagne, même si des recrues restent au refuge.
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
- Les ressources et objets **non déposés dans le coffre** disparaissent lors du Game Over ; les héros de la campagne perdue ne reviennent pas.
- Les améliorations de bâtiments et les connaissances du bestiaire sont des exceptions explicites à cette perte.

## 3. Tableau de vérification des cas
| Cas | Résultat attendu |
|---|---|
| Retraite sans immobilisation | Survivants et biens effectivement emportés reviennent |
| Retraite avec héros immobilisé, libéré | Groupe peut fuir avec le héros libéré |
| Retraite avec héros immobilisé, abandonné | Survivants fuient ; biens du héros restent avec lui |
| Mort des quatre combattants | Game Over définitif |
| Nouvelle campagne après Game Over | Bestiaire, bâtiments/niveaux, contenu du coffre conservés |
| Or ou objet hors coffre au Game Over | Perdu |
| Équipement porté par les héros au Game Over | Perdu |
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
- Pendant l'exploration, **le monde continue d'évoluer quand le menu est ouvert** : déplacements, détection et événements.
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
- **Non réalisé :** validation du gameplay, audit GitHub, prototype, playtest, mise à jour de la bibl…63146 tokens truncated…modalités temporelles du retour et qualification du résultat de mission restent à préciser. Aucun test moteur exécuté.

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


### Registre des outils de développement — ARCH-12 (2026-12-02)

Inventaire technique non normatif, sans validation de gameplay :

- `docs/qa/validate_arch12_traceability.py` — contrôle structurel des 80 règles ; tests `tests/test_arch12_traceability.py`.
- `tools/qa/arch12_spec_validator.py` — inventaire et catégories des 70 scénarios ; tests `tests/python/test_arch12_spec_validator.py`.
- `tools/qa/arch12_reference_model.py` — modèle abstrait des branches causales résolues ; tests `tests/python/test_arch12_reference_model.py`.
- `docs/qa/v110_evidence_assurance.py` — assurance historique V1.10, distincte du runtime ARCH-12.
- Référentiel : `docs/qa/ARCH12_TRACEABILITY_AND_SCENARIOS_2026-11-26.md` et `docs/qa/ARCH12_FUNCTIONAL_TEST_SPEC_2026-11-26.md`.

MC-007 reste ouverte ; aucun des 70 scénarios fonctionnels n'est déclaré exécuté. Les outils ne constituent pas une implémentation du jeu.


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

### Registre des outils de développement — banc équipements 2D (#668)

- Scène isolée : `scenes/tests/combatant_equipment_rig_preview.tscn` ; lancement `godot --path . res://scenes/tests/combatant_equipment_rig_preview.tscn`.
- Script : `scripts/tests/combatant_equipment_rig_preview.gd` ; Skeleton2D/Bone2D et ancres tête/main.
- Candidats non canoniques et empreintes : `art/candidates/litd1_equipment_rig/equipment_manifest.json` et quatre PNG associés.
- Contrôle : `.github/workflows/equipment-rig-integrity.yml` (commit ce751639023cde19510209f093047b60999a2030), résultats à vérifier.
- Révision du banc initial : c6e70620717030c83413516c0b7e77e77793055b. Mannequins géométriques, pas de clips animés, arme de Seth non définie ; aucun équipement canonique ni scène de production modifiés. Contrôle graphique historique rapporté dans #668, non reproduit ici. Ne pas assimiler ce banc à un rig générique par physionomie.

### GAMEPLAY-LAB-01 — Réconciliation et sécurisation CI (2026-12-02)

- Réconciliation effectuée sur une branche de travail dérivée de `dev/gameplay-lab-01`, sans mise à jour de `main` : base `main` `be07b1fa26fbac68c0d7cbc2df8fdc851b9d7cb7`, tête source de la PR #682 `98ef6f78240f054b23c006806132672abd570537`, ancêtre commun `cdb3a5a8bde4e55c9af0ffecd1759d26a235c718`. PR #682 reste ouverte et non fusionnée.
- Le seul conflit était ce document maître ; les deux entrées de GAMEPLAY-LAB-01 et du banc équipements 2D (#668) sont conservées ensemble. Les 8 fichiers de #668 ont été comparés par identifiants de blobs Git et correspondent exactement à `main`. Les 30 fichiers préexistants sous `gameplay_lab/` correspondent exactement à la branche source. `.github/workflows/lab-check.yml` est modifié intentionnellement pour ajouter les contrôles ci-dessous.
- Dépendances d’exécution inventoriées depuis les imports : `jsonschema==4.26.0`, `numpy==2.5.5` et `scipy==1.18.1`. Sources directes : `gameplay_lab/requirements.in`; versions transitives et empreintes SHA-256 : `gameplay_lab/requirements.lock`. Installation prévue et reproductible avec `python -m pip install --require-hashes -r gameplay_lab/requirements.lock`.
- Vérification locale isolée : `pip-audit==2.10.1 --require-hashes -r gameplay_lab/requirements.lock` a rendu `No known vulnerabilities found`. Cette conclusion porte sur les avis connus dans la source PyPI au moment du contrôle ; elle ne prouve pas l'absence de vulnérabilité inconnue ni l'intégrité de tous les outils de la chaîne.
- Vérification locale des copies de travail : marqueur `LAB_INTEGRITY_OK`, 17/17 empreintes historiques, syntaxe Python analysée ; `LAB_UNITTESTS_OK 28/28`, 28 tests réussis en 1,324 s sous Python 3.12. Les scénarios historiques n'ont pas été exécutés.
- `LAB-CHECK` est configuré pour auditer les dépendances épinglées, installer le lock avec hachages, vérifier les sources historiques et exécuter exactement 28 tests. Checkout, setup-python et l'action PyPA pip-audit sont épinglés par SHA ; permissions `contents: read`, persistance des identifiants checkout désactivée. La réconciliation a été publiée sur la branche de la PR par le commit GitHub `4c0b3a71d0676d69d540aebf27767a61f9b5ea54` (parents : tête source `98ef6f78240f054b23c006806132672abd570537` et `main` `be07b1fa26fbac68c0d7cbc2df8fdc851b9d7cb7`). La PR est fusionnable (`mergeable: true`), ouverte et non fusionnée. À la vérification du 2 décembre, aucun run LAB-CHECK associé au commit n’était retourné pour les événements `pull_request` ou `push` ; aucun journal distant ne permet donc encore d’attester `LAB_INTEGRITY_OK`. La vérification après l’actualisation ne fait apparaître aucun run : l’interface Actions indique explicitement « This workflow does not exist » et l’API du dépôt renvoie 404 pour `.github/workflows/lab-check.yml` sur `main`. La définition existe uniquement sur la branche de la PR. GitHub exige la présence du fichier sur la branche par défaut pour `workflow_dispatch`; aucun bouton de lancement manuel n’est donc disponible. Le run `pull_request` n’a pas été créé malgré une PR fusionnable et ses chemins modifiés. En conséquence, `LAB_INTEGRITY_OK` n’est pas attesté dans des journaux GitHub. La PR séparée #683 (`ci/enable-lab-check-default-branch-20261202` → `main`) a été créée en brouillon au commit de branche `80c5fe4b1df2b1666248ffebc1103cc2df8a620a`; elle ajoute uniquement `.github/workflows/lab-check.yml`, sans code de laboratoire ni gameplay. Son filtre `pull_request` cible `gameplay_lab/**` pour ne pas exécuter le laboratoire absent de cette PR d’amorçage. Elle n’est pas fusionnée : le déclenchement manuel et la vérification des journaux de #682 restent en attente de sa revue et de sa fusion. La PR #682 reste ouverte et non fusionnée.
- Aucun fichier de règle ou d'implémentation de gameplay n'a été modifié. Réserves maintenues : exécution Linux seulement (`fcntl`), aucune sandbox système dédiée ; le job CI exécute les tests de la PR et ne reçoit qu'un jeton GitHub en lecture. Les résultats locaux ne sont pas un résultat GitHub CI. La PR n'est pas fusionnée dans `main`.
