# Sons et musiques · Acoustique des espaces

**Date :** 4 décembre 2026. **Statut :** études documentaires ; essais proposés non réalisés. **Utilité :** pertinente pour le mix, l’ambiance, le Foley ou la composition LITD selon le dossier. **Confiance :** élevée sur ce que les sources décrivent, moyenne sur les transferts perceptifs ; une notice de collection ne prouve pas une propriété mesurée. **Droits :** toutes les références sont `REFERENCE_ONLY` ; aucun actif ni enregistrement importé, aucune autorisation de réemploi déduite. **Revalidation :** si la source, la scène de jeu, le moteur épinglé, le contexte culturel, la titularité ou les résultats d’écoute changent. Voir [étude des droits](ETUDE_DROITS_AUDIO_LITD.md).

En plus des sons eux-mêmes, le [catalogue](CATALOG_V1.md) demande d’étudier le chemin entre une source et l’auditeur. Séparer émission, distance, premières réflexions, décroissance tardive, masquage et passage de zone. Garder source et mix constants pour isoler l’acoustique. La spatialisation par zones 2D et des systèmes géométriques avancés sont comparés comme options documentaires, sans sélection ni preuve de gain.

<a id="son-c-aco-01"></a>

## SON-C-ACO-01 · Petite pièce

**Preuves, comparaison et limite.** Une source très proche, un retour très court et une queue brève sont des variables distinctes. Une petite pièce dure et vide n’est pas nécessairement plus mate qu’une grande pièce meublée ; le volume visuel ne renseigne pas sur l’absorption.

**Application à LITD et épreuve proposée.** Comparer le même pas sec à un retour discret et à une queue longue contrôlée, en gardant distance et volume. Rejeter si la direction du pas est perdue ou si la petite pièce est systématiquement prise pour un hall.

**Sources directes.** [Godot, flux et zones audio (stable)](https://docs.godotengine.org/en/stable/tutorials/audio/audio_streams.html) ; [Godot, effets audio (stable)](https://docs.godotengine.org/en/stable/tutorials/audio/audio_effects.html).

<a id="son-c-aco-02"></a>

## SON-C-ACO-02 · Hall

**Preuves, comparaison et limite.** Un hall peut être identifié par une part réfléchie sans multiplier les répétitions détachées. Le contre-exemple est un hall occupé ou garni de matières absorbantes : la sensation d’ampleur peut venir de la relation source-auditeur plus que d’une longue queue.

**Application à LITD et épreuve proposée.** Tester la même voix fictive dans hall vide suggéré et hall feutré. Vérifier la lisibilité et la sortie de l’espace pendant une phrase, sans modifier la règle d’interaction ni déclencher plusieurs scènes sonores.

**Sources directes.** [Godot, effets audio (stable)](https://docs.godotengine.org/en/stable/tutorials/audio/audio_effects.html) ; [Audiokinetic, démonstrations de propagation et réflexions](https://info.audiokinetic.com/gdc2019_demos).

<a id="son-c-aco-03"></a>

## SON-C-ACO-03 · Tunnel

**Preuves, comparaison et limite.** Les réflexions orientées et l’effet d’un coude ne reviennent pas à allonger uniformément une réverbération. Comparer un retard lisible à une atténuation locale ; les démonstrations de portails du fournisseur ne prouvent aucun besoin de middleware.

**Application à LITD et épreuve proposée.** Prendre un son de goutte original hors axe et comparer deux lectures : retour séparé, puis son direct atténué. Rejeter l’écho si perçu comme seconde goutte interactive ou si l’on entend une fuite du tunnel depuis une salle sans connexion.

**Sources directes.** [Godot, délai audio (stable)](https://docs.godotengine.org/en/stable/classes/class_audioeffectdelay.html) ; [Audiokinetic, démonstrations de propagation et réflexions](https://info.audiokinetic.com/gdc2019_demos).

<a id="son-c-aco-04"></a>

## SON-C-ACO-04 · Grotte : acoustique et géométrie

**Preuves, comparaison et limite.** Le relevé troglodytique est un cas géométrique situé, non un modèle de toute grotte. Séparer retour consécutif à la forme, absence possible de réflexion marquée et couche de gouttes qui appartient à l’ambiance SON-02-06. Une cavité irrégulière n’est pas un hall mal éclairé.

**Application à LITD et épreuve proposée.** Comparer alcôve fictive sèche à galerie ouverte sur une cavité plus réfléchissante, avec la même impulsion de pierre originale. Contrôler que les répétitions ne font pas croire à plusieurs pas ; aucune réponse impulsionnelle tierce importée.

**Sources directes.** [Relevé acoustique d’une église troglodytique](https://doi.org/10.3390/app16125935) ; [Godot, effets audio (stable)](https://docs.godotengine.org/en/stable/tutorials/audio/audio_effects.html).

<a id="son-c-aco-05"></a>

## SON-C-ACO-05 · Forêt : lisière et propagation

**Preuves, comparaison et limite.** Une mesure de lisière ne décrit ni toute forêt ni la seule action de la végétation : le sol et la disposition de la source diffèrent. Comparer la propagation à la texture audible des feuilles, qui constitue une autre couche.

**Application à LITD et épreuve proposée.** Essayer forêt dense, clairière et limite entre les deux sur un même bruit fictif. Faire varier le fond indépendamment de la portée de l’événement ; abandonner un filtre indiscriminé s’il efface les pas ou simule une paroi solide.

**Sources directes.** [Expérience de propagation en lisière forestière](https://pubmed.ncbi.nlm.nih.gov/23654365/) ; [NPS, caractérisation du paysage sonore](https://www.nps.gov/subjects/sound/rm47-1-introduction.htm).

<a id="son-c-aco-06"></a>

## SON-C-ACO-06 · Canyon

**Preuves, comparaison et limite.** Le NPS documente plusieurs stations et sources acoustiques, pas un profil unique d’écho. Une réponse discrète de paroi et un bruit de cours d’eau peuvent chacun donner une impression d’espace ouvert ; ils ne renseignent pas sur le même phénomène.

**Application à LITD et épreuve proposée.** Comparer fond large sans écho, retour unique et suite de retours à niveau équivalent. Rejeter les répétitions perçues comme une nouvelle action ; garder la distinction avec le tunnel en contrôlant écoute mono et casque.

**Sources directes.** [NPS, programme acoustique du Grand Canyon](https://www.nps.gov/grca/learn/nature/soundscape-program.htm) ; [Godot, délai audio (stable)](https://docs.godotengine.org/en/stable/classes/class_audioeffectdelay.html).

<a id="son-c-aco-07"></a>

## SON-C-ACO-07 · Extérieur ouvert

**Preuves, comparaison et limite.** L’absence d’enveloppe bâtie continue ne signifie pas silence ni absence de propagation. Vent, distance et source stable peuvent créer de la profondeur sans réverbération de salle. Le canyon extérieur constitue un contre-exemple à une règle « dehors = sec » universelle.

**Application à LITD et épreuve proposée.** Prendre une même ambiance de fond avec un signal local de différentes distances et une version sans signal. Rejeter l’arrangement si l’on entend un lieu fermé ou si un événement local disparaît sous un souffle constant. Aucun effet météo interactif.

**Sources directes.** [NPS, caractérisation du paysage sonore](https://www.nps.gov/subjects/sound/rm47-1-introduction.htm) ; [NPS, programme acoustique du Grand Canyon](https://www.nps.gov/grca/learn/nature/soundscape-program.htm).

<a id="son-c-aco-08"></a>

## SON-C-ACO-08 · Pluie, neige, eau : source et masque

**Preuves, comparaison et limite.** Le catalogue regroupe trois situations mais elles ne sont pas un filtre unique : pluie sur une surface et écoulement sont des sources ; la neige au sol peut aussi modifier la propagation, selon son état. Une eau fictive visible ne dicte pas une réponse acoustique sous-marine.

**Application à LITD et épreuve proposée.** Prévoir trois comparaisons séparées : pluie en fond avec et sans masque d’un pas, neige compactée visualisée avec un pas sec ou amorti, eau locale ou nappe sonore diffuse. Rejeter l’effet si une alerte est perdue ou si un changement visuel inchangé paraît mécanique.

**Sources directes.** [Étude des propriétés acoustiques de neige compactée](https://www.cambridge.org/core/journals/journal-of-glaciology/article/measurements-of-acoustic-properties-of-hardpack-snow/004022445D968A6F4A7A1E06F59204DF) ; [NPS, catalogue des témoins sonores de Yellowstone](https://www.nps.gov/yell/learn/photosmultimedia/soundlibrary.htm) ; [NPS, caractérisation du paysage sonore](https://www.nps.gov/subjects/sound/rm47-1-introduction.htm).

<a id="son-c-aco-09"></a>

## SON-C-ACO-09 · Surfaces absorbantes et réverbérantes

**Preuves, comparaison et limite.** Comparer absorption relative, décroissance tardive et éventuelle réflexion de proximité ; aucun réglage générique ne restitue un matériau réel sur toute la bande. Un changement de mobilier peut modifier le résultat sans changer la silhouette de la salle.

**Application à LITD et épreuve proposée.** Garder le son direct identique, varier seulement le niveau de la composante réfléchie entre deux espaces identiques. Mesurer surtout erreurs d’attribution et confort ; ne pas convertir ce test en exigence de simulation géométrique.

**Sources directes.** [Godot, effets audio (stable)](https://docs.godotengine.org/en/stable/tutorials/audio/audio_effects.html) ; [Relevé acoustique d’une église troglodytique](https://doi.org/10.3390/app16125935).

<a id="son-c-aco-10"></a>

## SON-C-ACO-10 · Distance, spatialisation et transitions

**Preuves, comparaison et limite.** Une atténuation 2D et un panoramique de source ne représentent ni occlusion ni réverbération à eux seuls. Les portails géométriques introduisent une logique et un coût supplémentaires ; une zone simple ne garantit pas non plus une transition sans rupture ou un comportement identique en mono.

**Application à LITD et épreuve proposée.** Comparer lecture directe seule et variation par zones sur une transition existante. Faire deux traversées inversées et changer rapidement de zone pour détecter les coupures, les queues résiduelles et les sources persistantes ; évaluer d’abord la configuration minimale dans la version Godot épinglée, sans décision de moteur.

**Sources directes.** [Godot, flux et zones audio (stable)](https://docs.godotengine.org/en/stable/tutorials/audio/audio_streams.html) ; [Audiokinetic, démonstrations de propagation et réflexions](https://info.audiokinetic.com/gdc2019_demos).

[Retour au bilan de réconciliation](BILAN_RECONCILIATION_SONS_MUSIQUES.md).
