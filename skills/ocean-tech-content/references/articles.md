# Articles du blog

Créer `content/articles/nom.md` en suivant les articles existants.

~~~yaml
---
title: "Titre de l’article"
description: "Résumé pour la liste et les moteurs de recherche"
date: 2026-03-01
author: "Nom de l’auteur·ice"
image: "/images/articles/photo.jpg"
imageAlt: "Description de ce que montre la photo"
---
~~~

Déposer l’original dans `assets/images/articles/` ou réutiliser une photo
existante avec son chemin public. L’auteur et la photo sont facultatifs.
Le visuel sert à la couverture, aux cartes et aux métadonnées sociales.
`socialImage` et `socialImageAlt` permettent de choisir un autre visuel social.
Hugo génère le JSON-LD `BlogPosting` depuis les champs disponibles.
Ajouter `lastmod: 2026-03-05` uniquement si l’article a réellement été mis à
jour à cette date, après sa publication. Cette date alimente `dateModified`.
