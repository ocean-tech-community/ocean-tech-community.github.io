# Ocean Tech — instructions pour les agents

Ce fichier est la mémoire de travail du dépôt. Lis-le avant toute modification
et applique-le par défaut, sauf instruction explicite plus récente de l’équipe.

## Communication avec l’équipe

- Le site et les échanges sont en français. Rédige en français, avec un ton
  direct, chaleureux et concret.
- Prends des initiatives raisonnables et explique brièvement ce qui a été
  modifié. Ne redemande pas une précision qui peut être déduite du dépôt.
- En cas d’ambiguïté qui changerait réellement le périmètre, pose une question
  courte avant d’agir.

## Intention produit et éditoriale

Ocean Tech est la communauté tech & produit de la côte basco-landaise. Le site
doit faciliter la participation, les prises de parole et les partenariats
locaux, avec une communication inclusive et sans posture marketing excessive.

- Tutoyer la personne qui lit.
- Utiliser une écriture inclusive naturelle (`participant·es`, `curieux·ses`)
  sans la rendre lourde.
- Mettre en avant les expériences concrètes, les échanges entre pairs et
  l’accessibilité : venir seul·e et ne pas être expert·e sont parfaitement OK.
- Ne pas confondre les formats : apéros informels, soirées avec talks, Labs de
  pratique entre pairs.
- Vérifier les dates, lieux, partenaires, chiffres et URLs avant de les publier.
  Ne pas inventer d’informations événementielles ou de promesses de sponsoring.

## Conventions du projet

- Le site est un site statique Hugo. Les sources sont dans `content/`,
  `layouts/`, `assets/`, `static/`, `i18n/fr.yaml` et `hugo.yaml`.
- Ne jamais modifier `public/` manuellement : c’est le résultat de la build.
- Mettre les textes réutilisés de l’interface dans `i18n/fr.yaml` plutôt que de
  les dupliquer dans les layouts.
- Réutiliser les partials et shortcodes existants avant de créer du HTML ou des
  liens dupliqués.
- Conserver la navigation, le rendu mobile, les libellés ARIA et les attributs
  de sécurité des liens externes (`noopener noreferrer`).
- Préserver les métadonnées SEO et les données structurées dans
  `layouts/_default/baseof.html`.
- Ne pas ajouter une dépendance JavaScript ou un service externe pour résoudre
  une interaction simple.

## Contenu et événements

- Les pages éditoriales se trouvent dans `content/*.md`.
- Les événements sont dans `content/evenements/*.md` ; leurs photos vont dans
  `assets/images/events/`. Déposer uniquement l’original (JPEG, PNG ou WebP).
  Dans le front matter Markdown, conserver le chemin public et décrire la photo.

  ```yaml
  gallery:
    - image: "/images/events/nom-de-la-photo.jpg"
      alt: "Une intervenante répond aux questions du public"
  ```

- Pour les articles, utiliser `image` et `imageAlt`. Pour les autres photos
  locales, le chemin `/images/…` correspond à `assets/images/…`. Les originaux
  restent publics grâce au montage dans `hugo.yaml`. Ne pas les dupliquer dans
  `static/`. Garder les icônes et les cartes sociales statiques.
- Réutiliser `layouts/partials/photo.html` dans les modèles. Les profils de
  largeur et la qualité WebP sont dans `params.photos` de `hugo.yaml`.
  Hugo génère les variantes à la compilation. Ne pas les versionner.
- Pour un nouvel événement, fournir au minimum titre, description, date et
  métadonnées `event`. Ajouter talks, intervenant·es et galerie seulement quand
  ces informations sont disponibles et validées.
- Exemple de front matter dans `content/evenements/nom.md` :

  ```yaml
  ---
  title: "Titre de la rencontre"
  description: "Résumé de la rencontre"
  date: 2026-03-01 # publication de la fiche
  event:
    type: talk # apero, talk ou lab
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
    # image: "/images/events/photo.jpg"
    # imageAlt: "Description de la photo"
  ---
  ```

  `date` règle la publication Hugo ; `startDate` et `endDate` décrivent la
  rencontre avec le décalage horaire local. L’URL d’inscription est facultative.
  Si tu renseignes une photo principale, ajoute son texte alternatif dans
  `event.imageAlt`. Sinon, le visuel du format dans `hugo.yaml` est utilisé.
  L’agenda classe les fiches par date de rencontre ; l’accueil affiche le
  prochain apéro ou talk, jamais un Lab. Les métadonnées sociales et le JSON-LD
  utilisent le même visuel ; le JSON-LD reprend aussi la canonique, l’adresse,
  l’inscription et les intervenant·es des `talks` disponibles.
- Garder les appels à l’action cohérents : rejoindre la communauté, s’inscrire
  au prochain rendez-vous, proposer un sujet ou devenir partenaire.

## Qualité et livraison

- Préserver les changements existants qui ne concernent pas la demande.
- Utiliser `apply_patch` pour les modifications de fichiers.
- Pour lancer le site localement avec rechargement automatique, exécuter
  `hugo server --buildDrafts`, puis ouvrir l’URL affichée par Hugo
  (habituellement `http://localhost:1313/`).
- Après une modification, lancer une vérification proportionnée au changement ;
  pour le site, préférer une build Hugo lorsqu’elle est disponible.
- Signaler clairement les limites, hypothèses ou éléments restant à valider.
- Ne pas committer, pousser, déployer ou modifier une configuration externe sans
  demande explicite.
