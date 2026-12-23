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

- Avant de travailler sur les dernières évolutions, vérifier la branche et les
  changements locaux avec `git status -sb`. Comparer avec `origin/main` si
  nécessaire avant de conclure qu’un fichier ou une fonctionnalité manque.
- Le site est un site statique Hugo. Les sources sont dans `content/`,
  `layouts/`, `assets/`, `static/`, `data/`, `i18n/fr.yaml` et `hugo.yaml`.
  Les menus sont dans `hugo.yaml` et les styles dans `static/css/main.css`.
- Ne jamais modifier `public/` manuellement : c’est le résultat de la build.
- Mettre les textes réutilisés de l’interface dans `i18n/fr.yaml` plutôt que de
  les dupliquer dans les layouts.
- Réutiliser les partials et shortcodes existants avant de créer du HTML ou des
  liens dupliqués.
- Conserver la navigation, le rendu mobile, les libellés ARIA et les attributs
  de sécurité des liens externes (`noopener noreferrer`).
- `layouts/_default/baseof.html` centralise les titres SEO, les cartes sociales
  et le JSON-LD (dont Event, BlogPosting et BreadcrumbList). Garder le titre
  visible dans `title` et réserver `seoTitle` aux titres de recherche spécifiques.
- Pour les liens internes des modèles, utiliser `relref`. Réutiliser
  `layouts/partials/back-link.html` pour les retours vers les listes.
- Ne pas ajouter une dépendance JavaScript ou un service externe pour résoudre
  une interaction simple.

## Contenu et événements

- Pour rédiger ou modifier une fiche événement ou un article, lire le skill
  [Ocean Tech Content](skills/ocean-tech-content/SKILL.md) et sa référence dédiée.
- Les pages éditoriales se trouvent dans `content/*.md` et le blog dans
  `content/articles/`. Distinguer les pages de liste `_index.md` des fiches.
- `content/agenda.md` liste les rencontres via le shortcode `evenements-list`.
  `content/evenements/_index.md` présente les formats. Les suggestions de
  soirées et Labs passés viennent de `layouts/partials/past-events.html`.
- Pour annoncer une rencontre, modifier sa fiche. L’accueil sélectionne le
  premier apéro ou la première soirée à venir depuis `layouts/partials/agenda.html`.
  Ne pas réintroduire `params.nextEvent`. La CI régénère le site chaque nuit.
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
- Pour les galeries des événements et de la communauté, conserver PhotoSwipe
  fourni dans `static/vendor/` et le partial `gallery.html`. Préserver
  `data-gallery`, les boutons `data-photo` et l’option `gallery` de `photo.html`.
- Réutiliser `layouts/partials/photo.html` dans les modèles. Les profils de
  largeur et la qualité WebP sont dans `params.photos` de `hugo.yaml`.
  Hugo génère les variantes à la compilation. Ne pas les versionner.
- Pour un nouvel événement, fournir au minimum titre, description, date et
  métadonnées `event`. Ajouter talks, intervenant·es et galerie seulement quand
  ces informations sont disponibles et validées.
- Garder les appels à l’action cohérents : rejoindre la communauté, s’inscrire
  au prochain rendez-vous, proposer un sujet ou devenir partenaire.

## Mesure d’audience

- Réutiliser `layouts/partials/analytics-attrs.html` pour les attributs de clic
  et `event-analytics.html` pour les données d’inscription.

- Umami est chargé uniquement en production. Pour les clics, utiliser les
  attributs natifs `data-umami-event` et `data-umami-event-*` ; le filtre de
  l’agenda utilise `window.umami?.track?.` après un changement effectif.
- Événements : `event-register-click` (slug, format, city si disponible,
  source : home ou event), `community-join-click`, `speaker-apply-click`,
  `partner-contact-click`, `conference-feedback-click`, `event-slides-click`
  (slug, talk : position `talk-N`, resource : pdf ou external), `agenda-filter`
  (format : all, apero, talk ou lab). Le slug vient du nom du fichier Hugo.
- Mesurer les clics, sans déduire une conversion. Limiter les propriétés aux
  métadonnées publiques et aux emplacements : aucun nom de personne, e-mail,
  contenu de formulaire ou URL complète. Ne pas instrumenter les galeries,
  réseaux sociaux ou confirmations d’inscription. Simuler Umami localement
  pour vérifier les événements sans envoyer de données de test en production.

## Qualité et livraison

- Préserver les changements existants qui ne concernent pas la demande.
- Utiliser `apply_patch` pour les modifications de fichiers.
- Pour lancer le site localement avec rechargement automatique, exécuter
  `hugo server --buildDrafts`, puis ouvrir l’URL affichée par Hugo
  (habituellement `http://localhost:1313/`).
- Vérifier le diff avec `git diff --check`. Pour le site, comparer `hugo version`
  à `HUGO_VERSION` dans `.github/workflows/hugo.yaml`, puis lancer
  `hugo --minify --environment production` et contrôler les pages concernées.
- Si l’interface change, tester sur mobile et ordinateur, y compris au clavier.
  Pour une galerie, vérifier les proportions, l’ouverture, la navigation et
  la fermeture avec Échap.
- Signaler clairement les limites, hypothèses ou éléments restant à valider.
- Ne pas committer, pousser, déployer ou modifier une configuration externe sans
  demande explicite.
