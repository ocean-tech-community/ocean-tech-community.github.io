# Fiches événement

Créer `content/evenements/nom.md`. La date Hugo contrôle la publication de la
fiche. Les dates de la rencontre incluent leur décalage horaire local.

~~~yaml
---
title: "Titre de la rencontre"
description: "Résumé de la rencontre"
date: 2026-03-01
event:
  type: apero # apero, talk ou lab
  name: "Titre de la rencontre"
  description: "Résumé de la rencontre"
  startDate: "2026-03-24T18:30:00+01:00"
  endDate: "2026-03-24T22:30:00+01:00"
  locationName: "Nom du lieu"
  streetAddress: "Adresse"
  postalCode: "Code postal"
  addressLocality: "Ville"
  addressCountry: "FR"
  url: "https://example.org/inscription"
---
~~~

Le type explicite `apero` ou `talk` rend la fiche éligible à la carte d’accueil.
Le type `lab` permet de classer les Labs dans l’agenda. Les fiches sans type
restent accessibles dans l’agenda. L’URL d’inscription et la fin sont facultatives.

Pour une photo principale, ajouter `image` et `imageAlt` dans `event`.
Déposer l’original dans `assets/images/events/` et utiliser son chemin
`/images/events/…`. Sans photo, les apéros et soirées utilisent le visuel de
`params.eventTypeImages` dans `hugo.yaml`. Les Labs sans photo n’ont pas de
visuel social ou JSON-LD propre. Ne pas attribuer une photo d’une autre rencontre
à un Lab.

Ajouter `talks` avec `title`, `speaker`, `abstract` et éventuellement
`speakerUrl` quand ces informations sont connues. Une `gallery` contient des
entrées `image` et `alt`. Hugo produit l’agenda, la carte d’accueil et le JSON-LD
depuis les fiches.
