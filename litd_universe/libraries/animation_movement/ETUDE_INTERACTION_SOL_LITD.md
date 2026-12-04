# ANI-05-07 : interaction au sol

**Date :** 4 décembre 2026. **Bibliothèque :** Animation et mouvement / Animation LITD. **Statut :** étude documentaire, transfert `experimental` non testé. **Pertinence LITD :** présentation de combat et rig de profils originaux. **Confiance :** élevée sur ce que les sources décrivent dans leur périmètre, moyenne sur le transfert visuel non mesuré.

## Besoin LITD

Vérifier que le contact au sol se lit dans les deux orientations du rig sans modifier navigation ni collision.

## Comparaison des preuves et limites

Les mesures de marche distinguent phases d’appui et de balancement. Le retournement de texture ne résout pas la latéralité des appuis, des signes et des attaches. L’enjeu visuel est le repère du pied chargé sur le décor, non une nouvelle règle de mouvement.

## Épreuve comparative proposée, non exécutée

Comparer repère de contact fixe et témoin glissant à chaque profil avec même trajectoire. Tester à position de sol inchangée, puis avec l’équipement original autorisé.

## Sources, droits et revalidation

- [Données biomécaniques de marche à pas et vitesses variables](https://pmc.ncbi.nlm.nih.gov/articles/PMC9669008/)
- [Documentation Godot sur Sprite2D et le retournement de texture](https://docs.godotengine.org/en/stable/classes/class_sprite2d.html#class-sprite2d-property-flip-h)

Corpus `REFERENCE_ONLY` : ni images, ni séquences, ni captations, ni chorégraphie tierce importées. Revalider sur preuve contradictoire, changement de modèle, d’échelle ou de version du moteur. Une variante contredite par l’essai reste non adoptée.

[Synthèse Animation LITD](ETUDE_PRINCIPES_ANIMATION_LITD.md) · [Registre général](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md)
