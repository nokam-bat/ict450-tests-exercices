# 1. Lecture et analyse

**ce qui est bien fait:**
les tests couvent des situations réalistes :
minuscules, espaces avant/après et au milieu, accents, tirets dans le prénom.

**les problèmes rencontrés:**
* nom de test trop vague (test_full)
* *6 asserts dans une seule fonction, si le deuxième échoue, on voit pas les suivants.*
* importe pas à partir du bon nom de fichier

**des suggestions d'améliorations concrètes:**
* importer pytest

* importer du bon fichier `identifiant.py`

* séparer le test en plusieurs tests précis bien nommés.

# Corriger les tests
* test_identifiant_sans_accent():

* test_identifiant_avec_accent_et_espaces():

* test_identifiant_avec_espaces_autour():

* test_identifiant_tout_en_majuscules_et_accent():

* test_identifiant_avec_nom_compose():

* test_identifiant_avec_prenom_accentue():
