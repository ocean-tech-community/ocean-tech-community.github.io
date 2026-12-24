# Dates du sitemap

Hugo utilise `lastmod` du front matter en priorité, puis la date d’auteur du
dernier commit du fichier. Pour une mise à jour éditoriale importante, renseigne
`lastmod` dans la fiche. La date de publication d’un article reste un minimum.
Les dates de rencontre restent dans `event.startDate` et `event.endDate`.
Une fiche sans date fiable ni historique Git n’a pas de `lastmod` dans le sitemap.

L’agenda tient compte des modifications des fiches et du passage à l’archive.
La frontière est minuit, heure de Paris, le lendemain de la fin de la rencontre,
comme dans l’affichage du site. L’accueil suit la carte du prochain apéro ou
talk. Les formats et les fiches de talks et Labs tiennent compte des suggestions
passées affichées. Les builds sans changement conservent les mêmes dates.

L’historique Git date le fichier entier. Un changement purement technique peut
donc avancer sa date. Les modifications des modèles et les suppressions de
fiches ne sont pas datées automatiquement dans les pages dépendantes. Une
date éditoriale explicite peut servir à signaler une modification importante.
La CI récupère l’historique complet avec `fetch-depth: 0`.

Pour vérifier les règles avec une horloge simulée

```sh
python3 -m unittest discover -s tests
hugo --minify --environment production --destination /tmp/ocean-sitemap
```
