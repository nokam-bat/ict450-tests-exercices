# identifier les erreurs dans le code ou dans les tests et corriger

**Lancer la suite de test avec :** ` pytest test_code_bug.py --tb=short `

**Résultat:** 
Failures : 
* `test_ajouter` : ça doit ajouter mais dans la fonction on a - au lieu de +.
**Correction :** remplacer le - par +

* `test_est_adulte_vrai` : le test dit que 18 ans n'est pas adulte.
**Correction :** changer la fonction en ajoutant `>=18`

* `test_inexistant` : multiplier est pas définit. (NameError).
**Correction :** créer la fonction `multiplier(a,b)` et l'importer dans `test_code_bug.py`