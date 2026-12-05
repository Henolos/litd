# Guide d’application V2.3 — référence approuvée

> **Statut courant : approuvé explicitement par l’utilisateur comme guide commun d’application de la méthode V2.3.** Les en-têtes « révision pour approbation » et les mentions de proposition conservées ci-dessous décrivent les états historiques des brouillons. Elles ne rendent pas le guide courant en attente. Les procédures MT-001 à MT-010 sont des compléments opérationnels subordonnés à la méthode normative ; elles n’accordent aucune dérogation.
>
> La date exacte de l’échange d’approbation n’étant pas transcrite dans le PDF source, elle n’est pas reconstituée ici. L’approbation du guide ne constitue pas une certification technique ni la preuve qu’un contrôle est effectivement imposé par un outil.

Guide opérationnel V2.3 — référence approuvée
Le guide V2.2 révision a ci-dessous est conservé comme socle historique. Appliquer aussi l’annexe V2.3 A–F
révisée. Les précisions ci-dessous gouvernent l’application du guide historique sans réduire les obligations
normatives.

Guide d’application modulaire V2.2 — proposition du 25
novembre 2026
Ce guide accompagne la méthode normative V2.2. Il ne remplace aucune obligation du socle. Charger les sections
indiquées et leurs dépendances avant action ; en cas de doute, consulter la référence complète.

Socle à appliquer à chaque intervention
Pour une demande simple, appliquer ces principes implicitement sans fiche obligatoire. Formaliser contrat et
matrice pour les chantiers significatifs ; ne jamais réduire les contrôles exigés par le risque.
1. Identifier objectif, périmètre, autorisations, risque et sources nécessaires. Ne pas inventer de validation.
2. Vérifier les sources et distinguer faits, hypothèses et limites. Utiliser les outils autorisés les moins privilégiés.
3. Exécuter les actions autorisées jusqu'au résultat ou à une condition d'arrêt ; conserver les preuves et protéger
les données.
4. Vérifier le résultat et les effets secondaires ; ne pas confondre réalisation, test et validation.
5. Pour un projet, communiquer statut, deux avancements justifiés, reste à faire et point de reprise.
6. Avant de présenter des choix ou options à arbitrer, effectuer des recherches Internet pertinentes sur ces
options. Présenter les sources, les faits vérifiés, les déductions et les incertitudes ; si la recherche est
impossible ou ne trouve pas de source utile, le signaler avant la proposition.
7. Après chaque validation utilisateur, ajouter à sa trace ou au registre la consigne de rechercher sur Internet les
éléments pertinents avant les prochains choix liés à la décision. Effectuer cette recherche avant la proposition
suivante et noter sources et date dans le registre lorsque son format le permet.
8. Lorsqu'un outil ou composant utile au développement est créé (validateur, simulateur, script, générateur ou
outil de test, par exemple), inscrire dans le document maître du projet son emplacement exact et vérifié
(dépôt, chemin et référence de version disponible), sa fonction et les informations nécessaires pour le
retrouver et le réutiliser. Actualiser cette trace en cas de déplacement ou de suppression.
9. Borner chaque audit avant son démarrage : objectif, périmètre, sources, preuves et critères attendus, budget
de temps ou d'effort et conditions d'arrêt. Le conclure dès que les critères sont atteints ou qu'une limite est
atteinte ; documenter les résultats et les contrôles restant ouverts. Ne pas répéter indéfiniment un audit
inchangé ni assimiler son arrêt à une réussite.

Procédure — choix et validations
1. Définir les options et les questions factuelles qui peuvent être vérifiées extérieurement.
2. Rechercher sur Internet avant de soumettre les options, en privilégiant les sources primaires et officielles, puis
des sources indépendantes lorsque cela aide à confronter les résultats.
3. Comparer les options selon le besoin du projet ; séparer faits vérifiés, déductions, préférences et incertitudes.
Citer les sources pertinentes dans la présentation.
4. Après la validation, consigner le texte validé et ajouter à la trace : « Avant de proposer les prochains choix liés
à cette décision, effectuer une recherche Internet pertinente et présenter les sources consultées. »
5. À la prochaine étape impliquant des choix, effectuer la recherche avant de les proposer et rattacher ses
sources et sa date à la nouvelle proposition ou au registre.

Procédure — outils et composants de développement
Pour chaque nouvel outil ou composant créé pour le développement, ajouter au document maître une entrée
permettant de le retrouver sans ambiguïté : nom, fonction, dépôt et chemin, PR/commit/révision disponibles,
mode d'exécution ou dépendances utiles, et état des vérifications. Vérifier le chemin dans la version citée et
mettre l'entrée à jour si l'emplacement ou l'état change.

Procédure — audits bornés
Avant l'audit, définir le résultat attendu, les sources à couvrir, les critères de conclusion et la limite de temps ou
d'effort. À l'échéance, à l'atteinte d'un critère ou après les tentatives prévues sans progrès, arrêter et rendre
compte : terminé, partiel, non concluant ou bloqué. Rouvrir uniquement après un déclencheur identifié
(changement matériel, incident, nouvelle exigence, preuve nouvelle ou blocage levé) et fixer un nouveau
périmètre. Les contrôles critiques restent obligatoires ; si les preuves manquent, garder la décision dépendante
bloquée.

Index des modules
Module                                                        Sections normatives à consulter en complément du socle

Recherche et analyse                                          3, 4, 14, 24, 33, 39, 40, 43, 48

Décisions et documentation                                    1, 2, 8, 14–18, 25, 28–31, 34, 39, 43, 44

Développement et GitHub                                       5, 6, 10, 16–24, 26–35, 43–49

Sécurité et données                                           9, 20, 26, 27, 33–39, 45–49

Direction artistique                                          7, 15–18, 22, 26, 29, 33–36, 43–45

Automatisation et pilotage                                    11–13, 18, 20–24, 26, 31, 33, 37, 38, 41, 42, 44–49

Audit et revue                                                22, 24, 26, 38, 40, 46, 49, 50

Ces sélections sont indicatives et cumulatives, non des exemptions. Pour tout chantier significatif, consulter
également 11–13, 18, 22, 23, 28 et 41. Pour tout risque critique, consulter 26, 27, 35, 36, 45 et 47.

Fiche de reprise minimale (exemple de structure)
Projet ; objectif ; version normative et empreinte ; sources et révisions ; décisions applicables ; autorisations ;
risque ; critères et poids ; budget et conditions d'arrêt ; preuves ; actions restantes ; prochaine action ; stockage
vérifié ou indisponible.

Exemples de comportement attendu
• PR en file de fusion : rapporter l'attente, contrôler la branche cible après fusion effective.
• Décision de vingt règles dont une manque : ne pas certifier l'intégralité ; rechercher la source originale et
suspendre l'intégration concernée.
• Donnée client dans un journal : ne pas la transmettre à un outil externe sans autorisation et contrôle de
destination ; produire une preuve minimisée.
• Budget épuisé : enregistrer le point de reprise, produire le résultat partiel vérifié, ne pas déclarer le travail fini.

Procédures opérationnelles complémentaires — retour d’expérience LITD
Les procédures MT-001 à MT-010 sont adoptées dans le guide V2.3 approuvé comme compléments opérationnels. Elles restent subordonnées au socle normatif et ne créent aucune dérogation.
• MT-001 : confirmer la fusion par métadonnées PR, SHA de fusion et lecture de la cible ; enregistrer les révisions.
Si la recherche textuelle échoue, inspecter les commits et lire les chemins modifiés directement.
• MT-002 : distinguer présence et nombre des règles, conformité textuelle à la source originale, et conformité
fonctionnelle ; ne pas déduire l’une de l’autre.
• MT-003 : rechercher les réserves devenues obsolètes après arbitrage ; proposer une mise à jour traçable sans
effacer l’historique.
• MT-004 : séparer CI de PR, merge queue, CI post-fusion et tests fonctionnels ; identifier chaque SHA et
événement.
• MT-005 : un statut global vert ne suffit pas à certifier la conformité.
• MT-006 : examiner jobs, étapes et journaux pertinents ; déclarer la couverture et les journaux inaccessibles.
• MT-007 : inventorier les contrôles non bloquants et leurs échecs ; rechercher la politique historique avant tout
durcissement.
• MT-008 : compter séparément réussites, échecs, ignorés et non exécutés ; ne pas additionner les répétitions
comme des tests distincts.

• MT-009 : qualifier les erreurs injectées par des tests négatifs à partir du code et des assertions ; sinon laisser la
qualification ouverte.
• MT-010 : ne jamais certifier la conformité historique à partir du seul document audité ; retrouver la proposition
et sa validation originales.

Fiche de contrôle V2.3
Fonction                          Entrée                            Sortie attendue                     Condition de refus

MC-001                            Demande, autorisations, risque    Contrat figé                        Hors périmètre

MC-002                            Résultat réel, source, révision   Preuve liée à l’affirmation         Origine ou couverture
insuffisante

MC-003                            Contrat, règles applicables       Matrice des contrôles               Contrôle obligatoire manquant

MC-004                            Jalons, poids, preuves            Deux avancements justifiés          Dénominateur inconnu : À
évaluer

MC-005                            État, révision, journal           Reprise vérifiable                  État obsolète ou altéré

MC-006                            Actions, erreurs, budget          Poursuite ou arrêt justifié         Dérive ou répétition sans
progrès

MC-007                            Résultats et preuves              Revue distincte adaptée             Indépendance critique absente

MC-008                            Critères et contrôles             Clôture ou liste des écarts         Obligation non satisfaite

Un refus ne suspend que l’action ou la conclusion dépendante ; poursuivre les actions sûres indépendantes. Avant
toute action critique, vérifier les garanties préalables obligatoires. Fixer les poids et critères avant réalisation, total
100 %, sans jalon obligatoire de poids nul. Compter les répétitions par cause et approche réelle. Pour les preuves,
appliquer les métadonnées de la section 33 et la confidentialité de la section 36.
Pour chaque fonction noter : non disponible, procédurale, prototype testé, ou contrôle effectivement imposé et
vérifié. Ne jamais déduire le dernier état des précédents. Dans les bilans significatifs préciser portée, preuve et
limite de chaque contrôle applicable. Réutiliser une seule fiche et les registres existants. Séparer approbation
documentaire, adoption procédurale et validation technique ; arrêter chaque phase selon ses critères préalables,
sans bloquer les usages sûrs autorisés pour attendre une certification technique.

Restitution minimale
Objectif ; résultat réel ; preuves ; limites ; statut ; deux avancements ; reste à faire ; prochaine action. Pour un
chantier critique, ajouter revue indépendante, autorisations et restauration.
Révision du 2 décembre 2026 : ajout d’une procédure d’audit borné avec critères d’arrêt et de réouverture.
L’arrêt d’un audit ne vaut pas réussite et ne dispense pas des contrôles obligatoires.
