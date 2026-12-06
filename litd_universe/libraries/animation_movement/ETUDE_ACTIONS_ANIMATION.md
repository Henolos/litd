# ANI-02 : Actions en animation

**Date :** 4 décembre 2026. **Statut :** synthèse documentaire rédigée, transfert `experimental` non testé. **Pertinence :** profils d’animation LITD, gabarits d’équipement et lisibilité des déplacements canoniques. **Confiance :** références expérimentales situées ; interprétation en jeu non mesurée.

## Comparaisons et conditions de transfert

La [locomotion comparée](../anatomy/ETUDE_LOCOMOTION_COMPAREE.md) documente la structure des appuis. Le présent thème compare la lecture des phases et des transitions à l’écran, pas les capacités du personnage. Définir quels repères restent stables, quels objets se détachent visuellement et quelle partie du déplacement provient déjà de la logique du jeu.

| Groupe d’actions | Comparaison | Condition pour retenir la piste |
| --- | --- | --- |
| Marche, course, sprint, arrêt et virage | Cadence, pas, orientation et fin du glissement | Montrer continuité et point d’arrêt sans déduire une valeur de vitesse ni retourner les pièces asymétriques à l’identique. |
| Saut, réception, franchissement, escalade, nage et ramper | Départ, phase libre ou supports alternés, nouveaux contacts | Conserver points d’appui et repères du décor ; ne pas créer de chemin ou de mode de déplacement. |
| Tomber et se relever | Rupture de support puis retour à une pose compatible | Une transition n’est pas le clip inverse ; pas de dégât, soin ou capacité dérivés de l’animation. |
| Pousser, tirer, soulever, porter, lancer et travailler | Raccord avec objet inerte, détachement visuel et synchronisation | Lisibilité de l’objet et de l’intention. Aucun procédé, geste offensif, projectile ou interaction ajouté. |

## Épreuve de synthèse, non exécutée

Préparer un témoin et deux variantes par famille sur une caméra fixe et deux orientations. Garder position finale, événements d’action, caractères d’accessoires et collisions identiques. Relever les erreurs de lecture du départ, de l’arrêt, du contact et de la disponibilité d’un accès. Qualifier d’abord des poses originales à faible coût ; l’ordre du tour et le résultat proviennent des règles du jeu, pas du calage d’un sprite.

## Études de détail (19/19)

- [ANI-02-01 · Marche](ETUDE_MARCHE_ACTION.md)
- [ANI-02-02 · course](ETUDE_COURSE_ACTION.md)
- [ANI-02-03 · sprint](ETUDE_SPRINT_ACTION.md)
- [ANI-02-04 · arrêt](ETUDE_ARRET_ACTION.md)
- [ANI-02-05 · virage](ETUDE_VIRAGE_ACTION.md)
- [ANI-02-06 · saut](ETUDE_SAUT_ACTION.md)
- [ANI-02-07 · réception](ETUDE_RECEPTION_ACTION.md)
- [ANI-02-08 · franchissement](ETUDE_FRANCHISSEMENT_ACTION.md)
- [ANI-02-09 · escalade](ETUDE_ESCALADE_ACTION.md)
- [ANI-02-10 · nage](ETUDE_NAGE_ACTION.md)
- [ANI-02-11 · ramper](ETUDE_RAMPER_ACTION.md)
- [ANI-02-12 · tomber](ETUDE_TOMBER_ACTION.md)
- [ANI-02-13 · se relever](ETUDE_SE_RELEVER_ACTION.md)
- [ANI-02-14 · pousser](ETUDE_POUSSER_ACTION.md)
- [ANI-02-15 · tirer](ETUDE_TIRER_ACTION.md)
- [ANI-02-16 · soulever](ETUDE_SOULEVER_ACTION.md)
- [ANI-02-17 · porter](ETUDE_PORTER_ACTION.md)
- [ANI-02-18 · lancer](ETUDE_LANCER_ACTION.md)
- [ANI-02-19 · travailler](ETUDE_TRAVAILLER_ACTION.md)

## Corpus, droits et conditions d’arrêt

- [Données biomécaniques de marche à pas et vitesses variables](https://pmc.ncbi.nlm.nih.gov/articles/PMC9669008/)
- [Expérience d’arrêt de marche planifié et non planifié](https://www.mdpi.com/2076-3417/13/12/7323)
- [Étude de la variation du dégagement du pied selon la tâche](https://pmc.ncbi.nlm.nih.gov/articles/PMC3747961/)
- [Étude de réceptions anticipées et imprévues](https://pmc.ncbi.nlm.nih.gov/articles/PMC6714375/)
- [Étude comparative de poussée et traction d’un objet inerte](https://pubmed.ncbi.nlm.nih.gov/8682516/)
- [Godot, pistes d’animation et interpolation](https://docs.godotengine.org/en/stable/tutorials/animation/animation_track_types.html)

Références `REFERENCE_ONLY`, sans actif externe repris. Rouvrir sur preuve contradictoire, changement d’échelle ou de capacité déjà validée. [Registre général](../../../docs/research/LITD1_REGISTRE_ETUDES_SOUS_THEMES.md).
