# VFX-03-08 · lumière volumétrique

- **Date :** 4 décembre 2026. **Statut :** étude documentaire, transfert proposé non testé. **Utilité :** direction artistique et lecture des effets dans les scènes existantes.
- **Confiance :** élevée sur ce que les sources décrivent, moyenne sur la lisibilité en jeu. Aucun changement de règle ni de moteur.

## Comparaison, preuve et limites

Les observations NASA illustrent comment des zones éclairées dans un milieu diffusant deviennent visibles ; une lumière 2D Godot ne reproduit pas par elle-même une diffusion volumique. Un faisceau peint peut être suffisant si sa perspective et ses occultations restent lisibles. Un cône attaché à l’écran peut au contraire traverser des occlusions visuelles.

## Application LITD et vérification

Comparer forme dessinée derrière les silhouettes, variation locale d’éclairage et superposition réduite avec masques. Noter traversées incohérentes, changements de contraste du HUD et temps d’image sur le moteur/version épinglés. N’en déduire ni bascule 3D ni simulation volumétrique nécessaire.

## Sources, droits et revalidation

- [NASA, rayons crépusculaires et diffusion de la lumière](https://science.nasa.gov/earth/earth-observatory/crepuscular-rays-and-light-scattering-150090/)
- [Godot, lumières et ombres en 2D](https://docs.godotengine.org/en/stable/tutorials/2d/2d_lights_and_shadows.html)
- [Godot, shaders CanvasItem](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/canvas_item_shader.html)

Sources `REFERENCE_ONLY` : aucun média téléchargé, utilisé ou importé. Revalider après évolution de la scène, des références, des droits ou du moteur épinglé, et au premier test pour les pistes expérimentales. Les exclusions restent en vigueur sans nouvelle validation explicite. [Synthèse](ETUDE_ENERGIE_NATURE_VFX.md).
