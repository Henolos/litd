# VFX-03-02 · braise

- **Date :** 4 décembre 2026. **Statut :** étude documentaire, transfert proposé non testé. **Utilité :** direction artistique et lecture des effets dans les scènes existantes.
- **Confiance :** élevée sur ce que les sources décrivent, moyenne sur la lisibilité en jeu. Aucun changement de règle ni de moteur.

## Comparaison, preuve et limites

Un point de matière chaude qui conserve une lueur lisible une fois la flamme disparue n’a pas la même fonction graphique qu’un trait d’étincelle très bref. Un point mobile trop brillant peut sembler être un projectile ou la cible d’une action ; une particule sombre peut simplement être une cendre.

## Application LITD et vérification

Comparer quelques points ponctuels à décroissance douce sur un foyer illustré et une solution statique par texture progressivement assombrie. Écarter si un joueur croit qu’un point transmet un effet ; contraster la braise avec la cendre étudiée au lot précédent. Aucune propagation de feu, ni manipulation de matière chaude.

## Sources, droits et revalidation

- [NIST, observation et visualisation du feu et des fumées](https://www.nist.gov/publications/note-visualizing-smoke-and-fire)
- [Godot, GPUParticles2D](https://docs.godotengine.org/en/stable/classes/class_gpuparticles2d.html)

Sources `REFERENCE_ONLY` : aucun média téléchargé, utilisé ou importé. Revalider après évolution de la scène, des références, des droits ou du moteur épinglé, et au premier test pour les pistes expérimentales. Les exclusions restent en vigueur sans nouvelle validation explicite. [Synthèse](ETUDE_ENERGIE_NATURE_VFX.md).
