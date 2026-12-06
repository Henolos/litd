# ANI-03-02 : transfert de poids

**Date :** 4 décembre 2026. **Bibliothèque :** Animation et mouvement / Combat. **Statut :** étude documentaire, transfert `experimental` non testé. **Pertinence LITD :** présentation du combat et rig de profils originaux. **Confiance :** élevée sur ce que les sources décrivent dans leur périmètre, moyenne sur le transfert visuel non mesuré.

## Besoin LITD

Préserver des appuis lisibles quand une silhouette change de pose ou de face pendant un tour.

## Comparaison des preuves et limites

La stabilité dynamique distingue position et mouvement de la masse ; l’ordre des pièces du sprite ne reproduit pas ces paramètres. Pour le jeu, vérifier la cohérence du pied chargé et du tronc plutôt que chercher une posture efficace dans un affrontement réel. La collision et le rang du combattant restent identiques.

## Épreuve comparative proposée, non exécutée

Superposer deux profils et deux poses fictives à repère de sol constant ; comparer dérive du pied et lecture de transfert, sans reproduire une technique ni définir de placement tactique.

## Sources, droits et revalidation

- [Hof, condition de stabilité dynamique](https://pubmed.ncbi.nlm.nih.gov/15519333/)
- [Godot, animation 2D par découpage](https://docs.godotengine.org/en/stable/tutorials/animation/cutout_animation.html)

Corpus `REFERENCE_ONLY` : ni images, ni séquences, ni captations, ni chorégraphie tierce importées. Revalider sur preuve contradictoire, changement de modèle, d’échelle ou de version du moteur. Une variante contredite par l’essai reste non adoptée.

[Synthèse Combat](ETUDE_PRESENTATION_COMBAT_ANIMATION.md) · [Registre général](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md)
