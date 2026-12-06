# VFX-01 · Atmosphère

**Date :** 4 décembre 2026. **Statut :** synthèse documentaire ; aucun rendu intégré ni essai effectué. **Utilité :** étagement visuel et lisibilité des décors et du combat. **Confiance :** élevée sur les références situées ; moyenne pour les effets perceptifs proposés. Aucun choix de rendu ou système de météo n’est adopté.

| Problème | Options à comparer | Risque de confusion |
| --- | --- | --- |
| Extinction du contraste | Profondeur peinte, voile local, couches en mouvement | Brouillard confondu avec une limite de visibilité de gameplay |
| Source et trajectoire | Chute de neige/pluie/cendre, départ près du sol pour le sable, départ local en bord d’eau pour les embruns | Les mêmes traits partout brouillent le lieu et l’origine |
| Durée visuelle | Dépôt statique, brève émission, couche diffuse | Givre lu comme affliction, fumée comme zone mécanique |
| Priorité à la lecture | Aucun effet, effet derrière silhouettes, effet de premier plan réduit | HUD recouvert, mouvement apparent du fond ou clignotements |

**Épreuve proposée :** exporter trois variantes originales de la même scène (statique, couches animées derrière les héros, particules en nombre limité), décor et actions identiques. Vérifier silhouettes, repères, absence de faux signaux et temps d’image sur les configurations de référence, en résolution réduite et avec effets réduits. Ne pas déduire une performance des capacités décrites par Godot ni une validation accessibilité d’un guide Web. La vapeur est conservée à titre documentaire uniquement ; ni condensation, ni transformations partielles, ni nouvelle règle. Les points flottants sont des formes fictives sans organisme ni mécanique.

## Études (12/12)

- [VFX-01-01 · Poussière](ETUDE_POUSSIERE_VFX01.md)
- [VFX-01-02 · brouillard](ETUDE_BROUILLARD_VFX01.md)
- [VFX-01-03 · cendre](ETUDE_CENDRE_VFX01.md)
- [VFX-01-04 · pollen/spores fictives](ETUDE_MOTES_FICTIFS_VFX01.md)
- [VFX-01-05 · vapeur](ETUDE_VAPEUR_REFERENCE_VFX01.md)
- [VFX-01-06 · pluie](ETUDE_PLUIE_VFX01.md)
- [VFX-01-07 · neige](ETUDE_NEIGE_VFX01.md)
- [VFX-01-08 · sable](ETUDE_SABLE_VFX01.md)
- [VFX-01-09 · embruns](ETUDE_EMBRUNS_VFX01.md)
- [VFX-01-10 · fumée](ETUDE_FUMEE_VFX01.md)
- [VFX-01-11 · chaleur](ETUDE_CHALEUR_VFX01.md)
- [VFX-01-12 · givre](ETUDE_GIVRE_VFX01.md)

[NOAA, phénomènes météorologiques](https://www.noaa.gov/jetstream/synoptic/types-of-weather-phenomena) · [Godot, particules 2D](https://docs.godotengine.org/en/stable/tutorials/2d/particle_systems_2d.html) · [W3C, garde-fou contre les clignotements](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html). Sources `REFERENCE_ONLY`. Revalider au premier essai, après évolution pertinente du canon ou du moteur, et si les conditions de réemploi évoluent.
