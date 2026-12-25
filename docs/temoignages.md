# Choisir et publier les témoignages

1. Sur demande, utiliser le connecteur Luma en lecture seule. Lister les rencontres passées Ocean Tech avec `list_events`, puis lire toutes les pages de `list_event_feedback` par rencontre. Distinguer les notes seules des commentaires avec `get_event_feedback_summary`.
2. Repérer des expériences concrètes et conserver les nuances. Écarter les avis sans participation réelle. Ne pas transformer une critique en recommandation en isolant sa partie positive.
3. Pour une citation, faire valider en privé le texte exact, les pages, la signature éventuelle et la publication dans le dépôt public avec son historique. Sans réponse, ne pas citer. Garder les accords, coordonnées et exports hors de Git.
4. Dans `data/temoignages.yaml`, garder trois entrées maximum sous `accueil` et une ou deux sous `apero` et `talk`. Chaque entrée contient `citation`, `prenom` et éventuellement `poste` si la personne confirme le libellé et sa publication. Omettre le prénom et le poste en cas d’anonymat et vérifier que le texte ne permet pas d’identifier la personne. Une liste vide `[]` masque le bloc.
5. Vérifier l’accueil et /evenements/ sur mobile et ordinateur avec `hugo server --buildDrafts`. Le workflow GitHub manuel « Vérifier les témoignages » contrôle la compilation et les emplacements sans déployer. Il sera disponible après intégration sur main.
6. Pour un retrait demandé à contact@oceantech.community, enlever toutes les occurrences, republier et vérifier les pages. Le retrait du site ne supprime pas les copies de l’historique Git.
