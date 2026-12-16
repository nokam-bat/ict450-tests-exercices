**pour installer PyTest:** `pip install pytest`

`python -m pytest <test_qqc.py> -v`

**installer les outils :** `python -m pip install pytest-html`

exécuter les tests de cet exercice et générer le rapport `python -m pytest test_qqc.py --html=rapport_tests.html --self-contained-html`

ouvrir le rapport : `Start-Process .\rapport.html`

`pytest test_qqc.py --tb=short `