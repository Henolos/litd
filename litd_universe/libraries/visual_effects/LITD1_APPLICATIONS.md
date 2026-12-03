# Effets visuels : applications LITD 1

- **Date et révision de référence :** 3 décembre 2026 ; état de la PR #688 à `c96080c` avant cet enrichissement.
- **Statut :** `experimental` pour les applications et épreuves proposées ; aucun changement de canon. **Utilité :** prioritaire.
- **Confiance :** élevée sur la couverture de l’index vérifié ; moyenne sur le transfert des références à LITD. Les contrôles proposés ne sont pas exécutés.
- **Systèmes LITD :** Lisibilité du combat et contrôle HUD ; aucune nouvelle affliction.
- **Cadre :** complément de l'[index encyclopédique](ENCYCLOPEDIC_INDEX_V2.md) et du [catalogue](CATALOG_V1.md), laissés intacts. [Bilan transversal](../../../docs/research/LITD1_BILAN_COUVERTURE_BIBLIOTHEQUES_2026-12-03.md).

## Travaux déjà engagés

## Lisibilité du HUD de combat

Mesurer le contraste des informations critiques lorsque les effets sont actifs, sur le fond réellement composé, en gardant visibles le focus et la cible.

[Fiche de recherche et critères d’essai](../../../docs/research/LITD1_LISIBILITE_HUD_COMBAT.md).

## Atmosphère

- **Application LITD :** Limiter poussière, brume et cendre à des couches lisibles qui aident à lire le plan ou le changement de milieu.
- **Limite ou vérification :** Tester l’interface et la cible sur le fond le plus lumineux ; aucun nouveau comportement de diffusion.

## Fluides

- **Application LITD :** Différencier un filet persistant, une éclaboussure brève et une nappe immobile par cadence et silhouette.
- **Limite ou vérification :** Effets purement visuels ; pas de nouvelle transition d’état, vapeur ou condensation de gameplay.

## Énergie/nature

- **Application LITD :** Coder nature et intensité d’un effet par rythme, forme et luminosité plutôt que par couleur seule.
- **Limite ou vérification :** Tester une vue en niveaux de gris et vérifier le coût avant de retenir un effet.

## Destruction

- **Application LITD :** Disposer fragments et poussière autour de l’origine visible, puis libérer rapidement les zones tactiquement utiles.
- **Limite ou vérification :** Le décor d’un impact ne doit pas simuler une destruction interactive ni obstruer les commandes.

## Fantastique LITD

- **Application LITD :** Conserver la séquence cause → signal → retombée et la relier aux règles déjà validées. Réutiliser la recette HUD existante.
- **Limite ou vérification :** Mesurer lisibilité à effets réduits ; aucun nouvel état ni VFX de production approuvé.

## Sources et conditions de réemploi

- [Godot — particules 2D](https://docs.godotengine.org/en/stable/tutorials/2d/particle_systems_2d.html) : outils candidats ; ne valide ni perf ni résultat LITD.
- [Godot — lumières et ombres 2D](https://docs.godotengine.org/en/stable/tutorials/2d/2d_lights_and_shadows.html) : capacités et limites des éclairages 2D.
- [W3C — usage de la couleur, WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color) : principe transférable ; pas une certification du HUD.
- [Microsoft — Xbox XAG 102](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102) : archive sur le contraste des informations et des fonds.
- [LITD — fiche HUD](../../../docs/research/LITD1_LISIBILITE_HUD_COMBAT.md) : grille existante, non exécutée.
- [LITD — document maître](../../../docs/conception/LITD1_DOCUMENT_MAITRE.md) : cadrage et état des décisions LITD 1.

Sources consultées le 3 décembre 2026. Toute source externe reste `REFERENCE_ONLY` dans ce lot ; aucun fichier tiers n’est importé et aucun droit de production n’est déduit. Les sources éclairent les principes ; les applications ci-dessus sont des propositions LITD, non des résultats démontrés. Revalider sur changement du canon pertinent, de la version de l’outil, de la référence ou des résultats d’un premier essai. Pour les pratiques vivantes et les objets sensibles, vérifier aussi les conditions propres à la communauté et ne pas assimiler visibilité publique et permission de réemploi.
