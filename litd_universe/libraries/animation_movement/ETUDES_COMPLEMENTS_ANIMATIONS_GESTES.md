# Gestes, transitions et présentation : compléments Animations et mouvements

**Date :** 4 décembre 2026. **Statut :** études documentaires rédigées, ni testées ni adoptées en jeu. **Confiance :** élevée sur ce que les sources décrivent dans leur périmètre, moyenne sur le transfert visuel. **Utilité :** rig 2D et poses originales des personnages. N = [notice](README.md) ; C = [catalogue](CATALOG_V1.md) ; S = [références initiales](SEED_REFERENCES.md).

## ANI-C01 · Accélération hors sprint

**Origine :** N. **Source :** [Mesures pendant des variations continues de locomotion](https://www.nature.com/articles/s41597-021-01057-9).

**Résultats et limites :** L’accélération visuelle peut changer espacement et cadence sans constituer un sprint. Les transitions mesurées dépendent de la tâche ; ne pas en dériver des vitesses de jeu.

**Épreuve LITD proposée, non exécutée :** Comparer une transition progressive et une lecture issue du seul raccourcissement du cycle. Garder position finale, durée de tour et collisions identiques.

## ANI-C02 · Décélération avant l’arrêt

**Origine :** N. **Source :** [Mesures selon la vitesse à l’arrêt de la marche](https://pubmed.ncbi.nlm.nih.gov/15336282/).

**Résultats et limites :** Une réduction de progression n’aboutit pas forcément à une pose immobile ; ANI-02-04 traite l’arrêt complet. Séparer changement de cadence et dérive du pied.

**Épreuve LITD proposée, non exécutée :** Comparer ralentissement suivi d’un pas et arrêt complet, à repère de sol constant ; ne pas déplacer la cellule logique.

## ANI-C03 · Follow-through

**Origine :** N. **Source :** [Godot, pistes d’animation](https://docs.godotengine.org/en/stable/tutorials/animation/animation_track_types.html) · [Données de posture avec charge](https://pmc.ncbi.nlm.nih.gov/articles/PMC3922835/).

**Résultats et limites :** L’inertie suggère un décalage ; ici la question est la traîne après un événement déjà terminé. Une couche souple peut finir après le corps mais sans retarder le HUD ni le prochain tour.

**Épreuve LITD proposée, non exécutée :** Comparer arrêt simultané, traîne courte et traîne trop visible. Mesurer les confusions sur la fin d’action et le flottement d’accessoires.

## ANI-C04 · Boiterie fictive

**Origine :** C. **Source :** [Étude de perception des marches asymétriques](https://pmc.ncbi.nlm.nih.gov/articles/PMC4342886/).

**Résultats et limites :** Une marche asymétrique peut se lire comme contrainte, choix de déplacement ou signal de pose ; elle ne permet pas de diagnostiquer une blessure ni de déduire une capacité. Distinguer allure persistante, réaction et signal canonique.

**Épreuve LITD proposée, non exécutée :** Comparer deux allures originales à la même vitesse écran. Ancrer l’effet voulu dans le contexte sans coder un malus par le seul contour.

## ANI-C05 · Montée

**Origine :** C. **Source :** [Comparaison ascendante et descendante lors de pas sur escalier](https://pubmed.ncbi.nlm.nih.gov/17126461/).

**Résultats et limites :** Une montée d’escalier ne se réduit ni à une escalade ni à un cycle plat translaté. Le transfert porte uniquement sur la lecture de la différence de niveau déjà représentée.

**Épreuve LITD proposée, non exécutée :** Comparer maintien des pieds sur les niveaux dessinés et version où les pieds traversent le décor. Aucun niveau atteignable ajouté.

## ANI-C06 · Descente

**Origine :** C. **Source :** [Mesures des transitions vers la descente et la montée](https://pubmed.ncbi.nlm.nih.gov/26830440/).

**Résultats et limites :** Une descente ne consiste pas nécessairement à inverser la montée : la préparation et le prochain appui diffèrent. Comparer les deux sans prescrire une manière réelle de descendre.

**Épreuve LITD proposée, non exécutée :** Tester raccord du pied au niveau inférieur et reprise de la marche au même point d’arrivée, sur accès déjà ouvert.

## ANI-C07 · Roulade de présentation

**Origine :** C. **Source :** [Étude cinématique d’un enchaînement gymnique et de sa lecture en phases](https://koreascience.kr/article/JAKO202406551896538.page).

**Résultats et limites :** Le corpus décrit une performance spécifique, pas une procédure à recopier. Dans le jeu, bascule graphique et pose finale peuvent se lire sans montrer le mouvement intermédiaire ni enseigner une technique.

**Épreuve LITD proposée, non exécutée :** Comparer coupure graphique et silhouette arrondie stylisée en deux instants. Écarter toute lecture de déplacement ou d’invulnérabilité inexistants.

## ANI-C08 · Danse

**Origine :** N/C. **Source :** [McNorm, étude de mouvements dansés et de leur perception](https://pmc.ncbi.nlm.nih.gov/articles/PMC8985749/).

**Résultats et limites :** Le rythme perçu dépend d’un enchaînement et du contexte ; une pose identique n’est pas une attribution fiable d’origine ou de signification. Composer des accents originaux, sans reprendre la trajectoire d’une performance.

**Épreuve LITD proposée, non exécutée :** Comparer deux phrases abstraites à même durée, avec puis sans accompagnement. Vérifier la lisibilité et préserver attribution, provenance et droits de la musique.

## ANI-C09 · S’agenouiller

**Origine :** C. **Source :** [Comparaison de phases observées lors de l’agenouillement](https://pmc.ncbi.nlm.nih.gov/articles/PMC8961915/).

**Résultats et limites :** Pose basse et abaissement transitoire se lisent différemment selon les points d’appui ; inverser un relevé de mouvement ne suffit pas à définir le redressement. Ne pas déduire une volonté de soumission de la géométrie seule.

**Épreuve LITD proposée, non exécutée :** Comparer pose stable et raccord original à un objet de décor, avec même résultat logique. Vérifier contact apparent, tissu et cadre.

## ANI-C10 · Gestuelle et contexte

**Origine :** N. **Source :** [Étude du contexte social dans la reconnaissance d’expressions corporelles](https://pmc.ncbi.nlm.nih.gov/articles/PMC2862946/).

**Résultats et limites :** Le geste seul ne définit pas la signification ; le contexte modifie les catégories perçues. Employer un signal de mise en scène, non un stéréotype culturel ou une instruction de combat.

**Épreuve LITD proposée, non exécutée :** Montrer le même geste original dans deux ambiances. Écarter une lecture confuse sans ajouter de catégorie émotionnelle obligatoire.

## ANI-C11 · Recul visuel et impact affiché

**Origine :** C. **Source :** [Microsoft, repères audiovisuels multicanaux](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103).

**Résultats et limites :** L’indice d’impact peut être confondu avec un recul de case ou un résultat qui n’a pas eu lieu ; la force perçue ne permet pas de déduire le dommage. Comparaison non opérationnelle distincte d’une réaction corporelle : concordance de la signalétique.

**Épreuve LITD proposée, non exécutée :** Comparer libellé, petit accent visuel et témoin sans animation à événement identique. Vérifier la lecture sans flash fort, secousse ni son.

## ANI-C12 · Effort en animation de décor

**Origine :** N/C. **Source :** [Comparaison de mouvements à expression corporelle variée](https://pmc.ncbi.nlm.nih.gov/articles/PMC8985749/) · [Données mesurées de portage](https://pmc.ncbi.nlm.nih.gov/articles/PMC3922835/).

**Résultats et limites :** Le poids perçu et l’effort apparent ne constituent pas une mesure de force ; les cas d’observation justifient un contraste de cadence et de posture visible, non une catégorie de fatigue. « Travailler » décrit l’activité ; ce complément isole l’impression d’effort.

**Épreuve LITD proposée, non exécutée :** Comparer même tâche fictive à rythme neutre et rythme plus retenu sans changer objet, vitesse logique ou condition de réussite.

## Droits et conditions d’arrêt

Corpus `REFERENCE_ONLY` : aucune image, captation, donnée de mouvement, musique, séquence, technique ou chorégraphie tierce importée. Les traditions sont étudiées comme patrimoines situés, sans méthode opérationnelle. Revalider sur nouvelle preuve, changement de modèle, d’échelle, de droits ou après un essai d’animation. Toute variante qui perturbe les accès, équipements ou capacités canoniques reste non adoptée. [Bilan du recoupement](BILAN_RECONCILIATION_ANIMATIONS.md).
