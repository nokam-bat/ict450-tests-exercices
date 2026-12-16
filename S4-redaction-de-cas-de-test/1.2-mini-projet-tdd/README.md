# validation de mot de passe en TDD
les mdp doivent respecter les critères de sécurité.

**Format à respecter:** 
Écrire le test → Le faire échouer (Red) → Implémenter juste ce qu’il faut (Green) → Refactoriser si besoin (Refactor).

## critères de mot de passe:
* Contient au moins 8 caractères
* Contient au moins une lettre majuscule
* Contient au moins un chiffre
* Ne contient pas d’espaces

## Red - j'écris d'abord les tests
## Green - j'écris la fonction
`import re` : `re` est un module

`re.search(r"[A-Z]", mdp)` : cherche si mdp contient au moins un caractère entre A et Z (majuscule ASCII). `r` indique une `raw string`

`re.search(r"[a-z]", mdp)` : cherche au moins un caractère entre a et z (minuscule ASCII).

`re.search(r"\d", mdp)` : \d représente un chiffre décimal (0-9), donc ça vérifie la présence d'au moins un chiffre.

Si le motif n'est pas trouvé, re.search(...) retourne None ; not re.search(...) vaut alors True et la fonction renvoie False