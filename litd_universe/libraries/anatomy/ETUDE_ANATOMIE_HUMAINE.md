# ANA-01 : Anatomie humaine pour LITD

**Date :** 4 décembre 2026. **Statut :** synthèse documentaire rédigée, transfert `experimental` ; aucun essai exécuté. **Utilité :** pertinente pour le rig 2D et la lecture à la caméra de combat. **Confiance :** élevée pour l’anatomie et les comparaisons situées, moyenne pour le transfert vers les sprites.

## Arbitrage transversal

La charpente ne se déduit pas de l’enveloppe visible. Les os établissent la longueur des segments, les articulations encadrent les degrés de liberté, les muscles et attaches produisent et transmettent les efforts, tandis que fascias, volumes adipeux, peau et vêtements influent différemment sur les contours. L’animation doit partir des changements de pose et d’appui, pas répliquer un écorché. Il faut garder la logique validée des profils et des équipements interchangeables sans décider d’une carte des blessures, de statistiques ou d’un changement de moteur.

| Question | Variantes à comparer | Critère de transfert |
| --- | --- | --- |
| Quel invariant pour un corps modulaire ? | Même charpente et enveloppes différentes ; variantes à segments différents ; accessoires retouchés localement | Préserver appuis, orientation de prise et points d’attache. Une circonférence ne révèle ni la structure ni la capacité. |
| Quel niveau pour le mouvement ? | Gabarit quasi rigide, correction locale peau/tissu et mouvements fins de repos | L’appui, le transfert du poids et la préhension priment sur les détails. Ne pas adopter une couche fine illisible en profil. |
| Où porter l’information utile ? | Orientation du visage, mouvement du corps, signes de perception déjà établis | Regard et oreille dessinés ne définissent pas une mécanique de ciblage. Le son n’est pas le seul signal accessible. |
| Comment varier les silhouettes ? | Proportions, âge apparent et style de démarche dissociés | Ne pas fixer un canon moyen, ni associer apparence, âge, origine et capacité. Les corpus contemporains ne sont pas un échantillon de l’univers fictif. |

## Épreuve de synthèse, non exécutée

Comparer trois personnages originaux en profil gauche et droit avec même cadence et mêmes poses, puis varier segment, volume ou attache un à un. Relever pied qui glisse, objet qui flotte, armure rigide qui se déforme et signe du HUD qui devient illisible. Comparer repos, marche et prise à main équipée. Garder la solution la plus simple qui conserve appuis et lisibilité ; soumettre toute modification de production aux validations prévues. Aucun seuil chiffré n’a été mesuré.

## Études de détail (16/16)

- [ANA-01-01 · Os](ETUDE_OS_HUMAINS.md)
- [ANA-01-02 · articulations](ETUDE_ARTICULATIONS_HUMAINES.md)
- [ANA-01-03 · muscles](ETUDE_MUSCLES_HUMAINS.md)
- [ANA-01-04 · tendons](ETUDE_TENDONS_HUMAINS.md)
- [ANA-01-05 · fascias](ETUDE_FASCIAS_HUMAINS.md)
- [ANA-01-06 · peau](ETUDE_PEAU_HUMAINE.md)
- [ANA-01-07 · graisse](ETUDE_GRAISSE_HUMAINE.md)
- [ANA-01-08 · proportions](ETUDE_PROPORTIONS_HUMAINES.md)
- [ANA-01-09 · respiration](ETUDE_RESPIRATION_HUMAINE.md)
- [ANA-01-10 · locomotion](ETUDE_LOCOMOTION_HUMAINE.md)
- [ANA-01-11 · préhension](ETUDE_PREHENSION.md)
- [ANA-01-12 · mastication](ETUDE_MASTICATION_HUMAINE.md)
- [ANA-01-13 · vision](ETUDE_VISION_HUMAINE.md)
- [ANA-01-14 · audition](ETUDE_AUDITION_HUMAINE.md)
- [ANA-01-15 · vieillissement](ETUDE_VIEILLISSEMENT_HUMAIN.md)
- [ANA-01-16 · variations individuelles](ETUDE_VARIATIONS_INDIVIDUELLES.md)

## Corpus, droits et conditions d’arrêt

- [OpenStax, architecture des os](https://openstax.org/books/anatomy-and-physiology/pages/6-3-bone-structure)
- [Étude anatomique sur la transmission des tensions à travers les fascias lombaires](https://pubmed.ncbi.nlm.nih.gov/14722403/)
- [CDC, données anthropométriques NHANES 2015–2018](https://stacks.cdc.gov/view/cdc/100478)
- [Données biomécaniques de marche à pas et vitesses variables](https://pmc.ncbi.nlm.nih.gov/articles/PMC9669008/)
- [National Institute on Aging, Baltimore Longitudinal Study of Aging](https://www.nia.nih.gov/research/labs/blsa/advances-aging-research)

Les études individuelles précisent les sources complémentaires. Références `REFERENCE_ONLY`, sans actif externe repris. Limite du corpus : anatomie humaine, non extrapolable telle quelle aux créatures. Rouvrir en cas d’échec au rig, de changement de distance ou d’équipement, de nouvelle décision de conception ou de divergence de preuve. [Registre général](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md).
