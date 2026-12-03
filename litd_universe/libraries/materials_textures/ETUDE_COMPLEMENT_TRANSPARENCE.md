# MAT-C69 : Transparence (distincte de translucidité)

**Bibliothèque :** Matériaux et textures / Compléments hors index. **Date :** 4 décembre 2026. **Statut :** étude documentaire rédigée ; application `experimental`, non testée. **Systèmes LITD :** lisibilité des décors, accessoires et surfaces du combat. **Utilité :** prioritaire pour les essais visuels ou de production envisagés. **Confiance :** élevée sur la distinction des cas documentés ; moyenne sur le transfert pictural, non mesuré.

## Besoin LITD

Séparer un fond visible, une transmission diffusante et un alpha de rendu, avec des conséquences différentes sur la silhouette.

## État des preuves, comparaison et contre-exemples

La littérature de rendu distingue trajet directionnel et diffusion sous la surface ; un alpha CanvasItem mélange des contributions sans faire apparaître une réfraction ou la profondeur matérielle par lui-même. Une vitre trouble, une étoffe ajourée et une matière translucide peuvent réduire le contraste du fond par des mécanismes distincts.

## Épreuve proposée, non exécutée

Comparer grille visible, forme floue et liseré peint transparent seulement en partie. Passer sur fond clair et chargé et vérifier lisibilité des deux profils ; aucun nouveau shader de production décidé.

## Sources, conditions de réemploi et de revalidation

Corpus borné à la question : documentation institutionnelle, scientifique ou de collections, sans prétendre identifier les matières d’après un seul trait visuel. Sources externes `REFERENCE_ONLY` : aucune image, texture ni autre ressource incorporée, aucun droit d’exploitation inféré. Réexaminer sur changement d’attribution, d’échelle de vue, d’éclairement, de destination de production ou à la première preuve expérimentale. Si l’épreuve contredit le transfert, consigner le témoin et garder le cas sans adoption.

- [Jensen, Marschner, Levoy et Hanrahan, transport sous-surface](https://graphics.stanford.edu/~srm/publications/SG01-subsurf-abstract.html)
- [Godot 4.7, shaders CanvasItem et mélange](https://docs.godotengine.org/en/4.7/tutorials/shaders/shader_reference/canvas_item_shader.html)
- [Corning Museum of Glass, Glass of the Romans](https://whatson.cmog.org/exhibitions-galleries/glass-romans)

[Recoupement de la bibliothèque](BILAN_RECONCILIATION_MATERIAUX.md) · [Registre des compléments](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md#réconciliation-des-autres-documents-matériaux-et-textures)
