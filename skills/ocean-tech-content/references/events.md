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

## Publication et agenda

- Prendre [l’apéro d’Anglet](../../../content/evenements/apero-anglet-janvier-2027.md)
  comme exemple d’annonce. Pour publier dès aujourd’hui, utiliser la date de
  publication dans `date` et réserver la date future à `event.startDate`.
  Vérifier le décalage Europe/Paris à la date de la rencontre.
- Renseigner `event.type` sur les nouvelles fiches. L’accueil retient la première
  rencontre à venir explicitement typée `apero` ou `talk`. Un `lab` reste dans
  l’agenda. Une ancienne fiche sans type est classée comme `talk` dans l’agenda
  mais reste exclue de la carte d’accueil.
- `event-ended.html` classe la rencontre comme passée le lendemain de
  `endDate` ou, à défaut, de `startDate`, lors de la prochaine compilation.
  Le bouton d’inscription suit cette règle et nécessite `event.url`.
- Pour rendre le lieu cliquable, vérifier la correspondance exacte entre
  `event.locationName` et la clé de `data/lieux.yaml` ainsi que le site du lieu.

## Visuels et compte rendu

Pour une photo principale, ajouter `image` et `imageAlt` dans `event`.
Déposer l’original dans `assets/images/events/` et utiliser son chemin
`/images/events/…`. Sans photo, les apéros et soirées utilisent le visuel de
`params.eventTypeImages` dans `hugo.yaml`. Les Labs sans photo n’ont pas de
visuel social ou JSON-LD propre. Ne pas attribuer une photo d’une autre rencontre
à un Lab.

Placer `talks` et `gallery` à la racine du front matter, au même niveau que
`event`. Voir la [soirée SD Worx](../../../content/evenements/soiree-sd-worx-decembre-2026.md)
pour la structure des talks et des supports. Chaque talk comprend `title`,
`speaker`, `abstract` et, si disponibles, `speakerUrl`, `slidesPdf` (chemin
`slides/nom.pdf` vers `static/slides/`) ou `slidesUrl` (Speaker Deck).
Chaque entrée de galerie contient `image` et `alt`. La galerie ne remplace
pas `event.image` dans la carte d’accueil ou les métadonnées.

## Contrôles après compilation

Vérifier la fiche, le filtre et l’ordre dans `/agenda/`, puis la carte
d’accueil si la rencontre est éligible. Contrôler le lien d’inscription,
les supports et la galerie lorsqu’ils existent. Comparer les dates, le lieu
et l’image du JSON-LD Event à la fiche. Pour un apéro, le titre SEO inclut
automatiquement la ville et la date sauf si `seoTitle` est renseigné.
