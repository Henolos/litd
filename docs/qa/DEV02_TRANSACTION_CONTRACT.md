# DEV-02 — Contrat transactionnel proposé, non validé
Références : BOU-G01–40, V8.3, EC03, PR #667 non fusionnée. Socle 6091316ac9938d4aba23d88c7c99e2b79f539b15. Aucun changement moteur autorisé par ce document.
## Contrat
G01–02 : audit DEV-01, SaveManager unique ; helpers internes permis sans second propriétaire de l'état.
G03–04 : instantané actif, secours protégé, registre ordonné ; aucun secours ancien chargé seul si révision confirmée supérieure.
G05–08 : enveloppe proposée campaign_id, transaction_id, base_revision, target_revision, format_version, canonical_version, payload, digest ; une seule écriture logique à la fois ; vérifier base et invariants, préparer, confirmer durablement, publier état, autoriser effets dépendants. Confirmation durable à démontrer sur Windows, pas assimilée à flush ou rename.
G09–10 : décès et succession prioritaires, transition atomique avec identités et conséquences ; aucune résurrection ni double successeur.
G11–13 : identifiants stables de récompense/crédit, résultats aléatoires et effets différés résolus conservés ; rejeu des changements confirmés uniquement.
G14–16 : propriétaire/localisation unique, quantités conservées selon sources et puits explicites ; EC03 biens au lieu de défaite ; position, carte, temps, missions, combat, guilde, héros, inventaire et événements cohérents.
G17–19 : chaîne contiguë de révisions ; transaction déjà appliquée identique = sans effet ; même ID contenu différent = refus ; aucun nouveau tirage.
G20–24 : invariants indépendants de l'empreinte ; représentation canonique versionnée, ordre des clés stable, types numériques définis, ordre des tableaux préservé ; divergence inexpliquée = refus. Algorithme et encodage à arbitrer.
G25–28 : migrations explicites par version, copie source protégée, contrôle des identités et conséquences, validation avant publication ; échec conserve source.
G29–32 : récupération depuis checkpoint prouvé et chaîne complète jusqu'à dernière confirmation démontrable ; si preuve de frontière absente ou chaîne incohérente, refuser sans écraser ; erreur explicite et diagnostic ; QA isolée.
G33–39 : SAV-T01–16, injection aux frontières, corruption, duplication, décès/capture/récompense/succession, reprise combat, migration et Windows. Tests de stockage opaques ne remplacent pas gameplay. G40 : aucune recette avant critères critiques et MC-007.
## Frontières proposées
Avant préparation : ancien état confirmé. Pendant préparation : aucune publication. Après confirmation durable : nouvelle révision obligatoire, même si checkpoint absent. Après publication : rejeu idempotent. Si confirmation ambiguë : refus, pas de choix arbitraire. La preuve de dernière confirmation doit résister à la perte de l'actif ; modèle de panne et ancrage restent à définir.
## Tests restants
T05 registre corrompu ; T06 double application ; T15 interruption réelle Windows ; T16 canonicalisation ; compléter T01–04/07–14 avec processus interrompu, invariants et gameplay réel. Tests négatifs attendus avant correction, puis non-régression. Aucun test supprimé.
## Décisions ouvertes
Sérialisation, algorithme, granularité, synchronisation Windows, ancrage de confirmation, fréquence checkpoints, compactage, limites de performance, migration et politique de conservation. Ne pas figer sans preuve et validation.
## Preuves DEV-01
37e9ff6aeb6487e804e25776f9d280422cc7d090 : 8/8 workflows, CI 46300791830, job 141465025199 1535 passed 2 warnings ; job 141465025525 11 OBSERVED, failures=0, GODOT_CI_STRICT_OK ; stockage 46300791759 job 141464967584 trois PASS. quality-full skipped. Aucun verdict de recette.
## Inventaire complémentaire
Catalogues lus : bestiary_catalog 92 références, hero_portrait_catalog 8, guild_npcs 7 (107 références distinctes entre ces trois listes), guild_new_npcs et guild_bestiary_research pointent vers bestiary_catalog ; JSON prototype et règles génération sans chemin res explicite. SaveManager : quatre modèles user:// (legacy, QA, autosave, slot) et dérivés temp/secours. Bestiaire et galerie chargent les chemins dynamiquement. Deux planches PNJ restent référencées. Existence binaire, empreintes et graphe exhaustif non vérifiés ; pas de clôture de cet inventaire.
