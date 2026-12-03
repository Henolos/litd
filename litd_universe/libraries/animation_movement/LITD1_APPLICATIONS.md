# Animations et mouvements : applications LITD 1

- **Date et révision de référence :** 3 décembre 2026 ; état de la PR #688 à `c96080c` avant cet enrichissement.
- **Statut :** `experimental` pour les applications et épreuves proposées ; aucun changement de canon. **Utilité :** prioritaire.
- **Confiance :** élevée sur la couverture de l’index vérifié ; moyenne sur le transfert des références à LITD. Les contrôles proposés ne sont pas exécutés.
- **Systèmes LITD :** Corps adaptables, banc rig 2D et poses originales.
- **Cadre :** complément de l'[index encyclopédique](ENCYCLOPEDIC_INDEX_V2.md) et du [catalogue](CATALOG_V1.md), laissés intacts. [Bilan transversal](../../../docs/research/LITD1_BILAN_COUVERTURE_BIBLIOTHEQUES_2026-12-03.md).

## Travaux déjà engagés

## Combattants 2D modulaires

Comparer pose, silhouette et rythme dans les deux orientations ; conserver une pose dessinée localement si le mouvement partagé déforme une silhouette.

[Fiche de recherche et critères d’essai](../../../docs/research/LITD1_RIG_2D_MODULAIRE.md).

## États humains

- **Application LITD :** Comparer repos, vigilance et fatigue sur le même combattant : changer amplitude et rythme avant de multiplier les gestes.
- **Limite ou vérification :** Vérifier que l’état se lit à petite échelle sans ajouter de diagnostic ou d’état de jeu.

## Actions

- **Application LITD :** Utiliser la préparation, l’appui, la relâche et l’arrêt pour différencier une action lourde d’une action légère dans les poses témoins.
- **Limite ou vérification :** Contrôler contact du pied, trajectoire de l’objet et maintien de la silhouette.

## Combat

- **Application LITD :** Décomposer la pose de combat en anticipation, impact visuel et récupération, sans recopier une chorégraphie ni modifier la résolution.
- **Limite ou vérification :** Le signal doit rester perceptible des deux côtés et ne pas masquer l’action ou le HUD.

## Non-humain

- **Application LITD :** Prendre une locomotion non humaine documentée pour étudier un principe de coordination, pas pour imposer un squelette humain à une forme segmentée ou aquatique.
- **Limite ou vérification :** Tester une boucle courte avant de mutualiser le rig ; plus d’articulations n’est pas automatiquement préférable.

## Animation LITD

- **Application LITD :** Réutiliser le banc rig 2D existant ; réserver à des poses dessinées les cas que le découpage déforme ou simplifie trop.
- **Limite ou vérification :** Comparer au témoin à l’échelle réelle de combat. Aucune animation de production validée.

## Sources et conditions de réemploi

- [Godot — animation découpée](https://docs.godotengine.org/en/stable/tutorials/animation/cutout_animation.html) : mécanisme documenté ; tutoriel à revalider en 4.7.
- [AMNH — locomotion des vertébrés aquatiques](https://www.amnh.org/learn-teach/resources-for-learning/hall-of-ocean-life/water-vertebrates-locomotion) : exemples comparatifs de déplacement en eau.
- [OpenStax — classification des articulations](https://openstax.org/books/anatomy-and-physiology-2e/pages/9-1-classification-of-joints) : manuel pédagogique pour articulations humaines.
- [Smithsonian Ocean — céphalopodes](https://ocean.si.edu/ocean-life/invertebrates/octopuses-squids-and-relatives) : formes et comportements d’invertébrés marins.
- [LITD — fiche rig 2D](../../../docs/research/LITD1_RIG_2D_MODULAIRE.md) : renvoi expérimental déjà présent dans la PR.
- [LITD — document maître](../../../docs/conception/LITD1_DOCUMENT_MAITRE.md) : cadrage et état des décisions LITD 1.

Sources consultées le 3 décembre 2026. Toute source externe reste `REFERENCE_ONLY` dans ce lot ; aucun fichier tiers n’est importé et aucun droit de production n’est déduit. Les sources éclairent les principes ; les applications ci-dessus sont des propositions LITD, non des résultats démontrés. Revalider sur changement du canon pertinent, de la version de l’outil, de la référence ou des résultats d’un premier essai. Pour les pratiques vivantes et les objets sensibles, vérifier aussi les conditions propres à la communauté et ne pas assimiler visibilité publique et permission de réemploi.
