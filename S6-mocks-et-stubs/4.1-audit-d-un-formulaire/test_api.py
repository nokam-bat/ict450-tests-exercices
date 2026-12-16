import pytest
import requests

BASE_URL = "http://localhost:5000"

def test_login_valid():
    # TODO: envoyer un POST /login avec identifiants valides
    # vérifier status 200 et message
    pass

def test_login_invalid():
    # TODO: POST /login avec mauvais mot de passe
    # vérifier status 401
    pass

def test_login_injection():
    # TODO: tester injection SQL dans le username
    # vérifier que la requête est rejetée ou que login échoue
    pass

def test_submit_xss():
    # TODO: POST /submit avec contenu contenant <script>
    # vérifier réponse 400 ou nettoyage
    pass

def test_submit_valid():
    # TODO: POST /submit avec contenu normal
    # vérifier succès 200
    pass

def test_admin_unauthenticated():
    # TODO: accès /admin sans login
    # vérifier 403 ou redirection
    pass

def test_admin_nonadmin():
    # TODO: login avec user simple puis accès /admin
    # vérifier 403
    pass

def test_admin_admin():
    # TODO: login admin puis accès /admin
    # vérifier 200 et message
    pass
