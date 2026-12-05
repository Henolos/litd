# JEU-04 · Localisation du HUD, de la carte et du journal de LITD 1

**Date :** 5 décembre 2026. **Statut :** étude documentaire, recette prête à exécuter, aucune exécution. **Utilité :** pertinente pour la tranche verticale, prioritaire si des textes dynamiques rendent une décision illisible. **Destination :** annexe des études comparatives de la [PR #688](https://github.com/Henolos/litd/pull/688), sans changement des 83 thèmes ni des 1 037 sous-thèmes indexés. **Révision inspectée :** `b5c1c70eb8da1069a1d255f6f037fba5708855e7`.

## Le problème LITD

La langue ne doit ni effacer un indice connu ni en inventer un. Le HUD doit faire comprendre la différence entre « résistance inconnue », « cible invalide », « immunité » et « application empêchée dans ce contexte ». La carte doit distinguer consulter, revenir à la vue active et engager un retour d'expédition. Dans le journal, distinguer rumeur, constat et information inconnue sans transformer le vocabulaire du monde en jargon de combat. Les libellés de test ci-dessous ne sont pas des décisions de rédaction ni une liste de langues à livrer.

Le [document maître sur main](https://github.com/Henolos/litd/blob/eead82957b2a2ebee5f1c4dd1a03c82ad43da327/docs/conception/LITD1_DOCUMENT_MAITRE.md) fixe un HUD plus clair et intuitif que Darkest Dungeon. La [recette JEU-02/05](https://github.com/Henolos/litd/blob/b5c1c70eb8da1069a1d255f6f037fba5708855e7/docs/research/LITD1_JEU02_JEU05_RECETTE_HUD_CARTE.md) sert de témoin à état identique. Ce nouveau lot teste l'effet du texte sur les mêmes décisions, pas une nouvelle scène ni une nouvelle règle.

## Constat vérifié et méthode

- [Configuration Godot](https://github.com/Henolos/litd/blob/b5c1c70eb8da1069a1d255f6f037fba5708855e7/project.godot) : 4.7, cadre logique 1280 × 720, étirement canvas_items ; aucune section d'internationalisation déclarée dans ce fichier. Le plus petit affichage pris en charge reste à confirmer. Ce constat ne prouve pas l'absence de traduction dans tous les scripts.
- [Hub](https://github.com/Henolos/litd/blob/b5c1c70eb8da1069a1d255f6f037fba5708855e7/scripts/ui/game_hub.gd) : libellés français affectés par script, dont « Quitter » et l'entrée du prototype. [Chargeur](https://github.com/Henolos/litd/blob/b5c1c70eb8da1069a1d255f6f037fba5708855e7/scripts/core/data_loader.gd) : équipement, dialogues et lore chargés depuis JSON. Vérifier l'origine du texte qui s'affiche réellement, sans supposer que l'extraction automatique repère les valeurs JSON.
- **Deux chemins à comparer sur une même poignée de chaînes** : extraction depuis scènes et GDScript ; inventaire explicite des seules chaînes joueur issues de données à l'exécution. Enregistrer correspondance entre identifiant métier (stable) et texte (traduisible). Mesurer sur les mêmes cas les omissions, faux positifs, doublons et substitutions de variables. Ne pas traduire les clés de sauvegarde, déclencheurs, IDs ni les noms propres protégés par le glossaire. Ne pas refaire tout le catalogue pour ce pilote.
- **CSV contre PO** : le CSV est une piste pour un petit lot plat ; les PO sont à examiner si contexte, pluriels ou relecture par langue sont nécessaires. La distinction se vérifie avec un même « Retour » dans deux contextes et un même message de quantité pour 0, 1 et 2, puis avec deux variables permutées. Ni format, ni langue de publication, ni nouvelle police ne sont arrêtés ici.

## Matrice de qualification proposée

| Cas | Observation à l'écran | Échec à relever |
| --- | --- | --- |
| LOC-01 · Résistance inconnue | Choisir une cible valide avec résistance non révélée. Séparer validité et connaissance, sans nombre ni résultat garanti. | L'inconnu ressemble à une impossibilité, ou la traduction révèle un état caché. |
| LOC-02 · Immunité / condition | À mécanique identique, distinguer immunité à l'affliction et affliction non appliquée faute de condition, par exemple si une blessure nécessaire n'a pas eu lieu. | La phrase transforme un empêchement circonstanciel en immunité ou confond dégâts et affliction. |
| LOC-03 · Quantité et ordre | Injecter 0, 1, 2 dans une seule ligne de compteur ; tester une phrase où nom et valeur doivent permuter. | Pluriel erroné, concaténation illisible, variable brute, écrasée ou inversée. |
| LOC-04 · Équipement long | Ouvrir un texte d'équipement allongé, avec état et différence utile au choix. | Débordement, mauvaise association nom/valeur ou action critique masquée. |
| LOC-05 · Journal et lore | Montrer le même lieu dans la carte et le journal ; conserver son nom et identifier si l'information est une rumeur ou un fait. | Variante de nom non motivée, rumeur présentée comme un fait, divulgation prématurée. |
| LOC-06 · Deux retours | Depuis un donjon, revenir de la consultation de carte ; comparer au véritable retour d'expédition. Capturer le focus clavier ou manette et la conséquence annoncée. | Focus perdu, texte indifférencié, déplacement inattendu. Comparer les états avant/après de la consultation. |
| LOC-07 · Texte absent | Provoquer sur un seul témoin un manque de traduction dans une copie de test ; noter langue effective, comportement de secours et alerte. | Clé brute, écran vide, mélange silencieux non détecté, changement d'état. |
| LOC-08 · Glyphes et mise en page | Comparer les accents et l'expansion à l'affichage nominal, puis au plus petit affichage officiellement retenu. Tester les polices réelles dès qu'une langue est retenue. | Glyphe manquant, coupure ou chevauchement empêchant d'agir. L'inversion du texte, si testée, n'inverse jamais la logique des rangs ni du parcours. |

### Exécution et preuves à conserver

1. Rejouer un seul état fixe de combat et de carte, avec le même SHA, données d'entrée et périphérique. Commencer à 1280 × 720. Capturer la chaîne témoin puis la même chaîne accentuée et allongée d'environ 30 %. Ne pas cumuler doublement des voyelles et allongement dans cette mesure. Ajouter séparément un vrai texte long et un test de caractère absent.
2. Pour chaque observation : cas, scène, SHA de build, locale demandée/effective, provenance de chaîne, police, largeur/échelle, périphérique, valeurs injectées, résultat, capture et, si pertinent, instantanés d'état avant/après. Le [test de carte existant](https://github.com/Henolos/litd/blob/b5c1c70eb8da1069a1d255f6f037fba5708855e7/tests/godot/test_map_playtest_headless.gd) peut servir à vérifier la conservation d'état, mais ne mesure pas ce que lit un joueur.
3. **Seuils proposés, non validés** : aucune clé brute, inversion de sens, fuite d'information cachée ni disparition d'une action critique dans les 8 cas. Pour LOC-01, LOC-02 et LOC-06, viser au moins 4 lecteurs sur 5 capables d'expliquer chaque état sans aide lors d'un petit test exploratoire ; rapporter les verbatims et erreurs, pas un taux de population. Une différence de confort sans perte de sens reste une observation, pas une régression de gameplay.
4. Si ça échoue, localiser d'abord la source : chaîne non collectée, traduction/contexte, mise en forme, police ou focus. Corriger la cause et refaire le seul témoin concerné plus le contrôle de non-régression. Ne pas raccourcir en supprimant la distinction métier. Un passage avec pseudotexte ne remplace jamais une revue en langue réelle.

## Sources, confiance et limites

- [Godot 4.7 : pseudolocalisation](https://docs.godotengine.org/en/4.7/tutorials/i18n/pseudolocalization.html), [internationalisation](https://docs.godotengine.org/en/4.7/tutorials/i18n/internationalizing_games.html) et [gettext](https://docs.godotengine.org/en/4.7/tutorials/i18n/localization_using_gettext.html). Le générateur POT annoncé couvre les scènes et scripts spécifiés ; les données chargées à l'exécution nécessitent une vérification séparée.
- [Xbox Accessibility Guideline 101](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101) : taille, mise à l'échelle et lecture du texte des interfaces. Cette référence ne valide ni une police ni des seuils LITD.
- Confiance élevée sur les références primaires et le constat à ce SHA, moyenne sur le transfert, inconnue sur la lisibilité et la couverture réelle. Sources `REFERENCE_ONLY`, aucune traduction, image ou ressource tierce réutilisée. Revalider à tout changement de règles d'affliction, de carte, de police, de format, de langue cible, de moteur ou d'affichage minimum.
