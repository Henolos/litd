# VFX-02-06 · ruissellement

- **Date :** 4 décembre 2026. **Statut :** étude documentaire, transfert proposé non testé. **Utilité :** direction artistique et lecture des effets dans les scènes existantes.
- **Confiance :** élevée sur ce que les sources décrivent, moyenne sur la lisibilité en jeu. Aucun changement de règle ni de moteur.

## Comparaison, preuve et limites

Le relief et la surface orientent l’écoulement ; pluie qui traverse l’air et ruissellement sur une paroi ne s’ancrent pas au même repère. Une ligne verticale répétée sur toute la façade efface gouttières, arêtes et zones sèches. Le schéma hydrologique n’impose aucune simulation à l’échelle de l’écran.

## Application LITD et vérification

Comparer quelques chemins peints ancrés à la géométrie à une animation surfacique courte, puis vérifier leur cohérence lors d’une transition de caméra. Écarter les traces prises pour chemins jouables. Gérer le recouvrement par des masques graphiques avant un modèle plus complexe.

## Sources, droits et revalidation

- [USGS, ruissellement de surface](https://www.usgs.gov/water-science-school/science/surface-runoff-and-water-cycle)
- [Godot, shaders CanvasItem](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/canvas_item_shader.html)

Sources `REFERENCE_ONLY` : aucun média téléchargé, utilisé ou importé. Revalider après évolution de la scène, des références, des droits ou du moteur épinglé, et au premier test pour les pistes expérimentales. Les exclusions restent en vigueur sans nouvelle validation explicite. [Synthèse](ETUDE_FLUIDES_VFX.md).
