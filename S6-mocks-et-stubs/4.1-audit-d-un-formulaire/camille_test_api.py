import pytest
import requests

BASE_URL = "http://localhost:5000"

def test_login_valid():
    # TODO: envoyer un POST /login avec identifiants valides
    # Arrange
    username = "user1"
    password = "pass1"
    login_url = BASE_URL + "/login"
    # Act
    response = requests.post(login_url, json={"username": username, "password": password})
    # Assert
    # vérifier status 200 et message
    assert response.status_code == 200
    assert response.json()["message"] == "Login successful"

def test_login_invalid():
    # TODO: POST /login avec mauvais mot de passe
    # Arrange
    username = "user1"
    password = "pass2"
    login_url = BASE_URL + "/login"
    # Act
    response = requests.post(login_url, json={"username": username, "password": password})
    # Assert
    # vérifier status 401
    assert response.status_code == 401

def test_login_injection():
    # TODO: tester injection SQL dans le username
    # Arrange
    username = "' OR 1=1 -- "
    password = "pass2"
    login_url = BASE_URL + "/login"
    # Act
    response = requests.post(login_url, json={"username": username, "password": password})
    # vérifier que la requête est rejetée ou que login échoue
    assert response.status_code == 401

def test_submit_xss():
    # TODO: POST /submit avec contenu contenant <script>
    # Arrange
    submit_url = BASE_URL + "/submit"
    content = "<script>alert('XSS')</script>"
    s = requests.Session() # Session
    # Login user
    username = "user1"
    password = "pass1"
    login_url = BASE_URL + "/login"
    # Login le user en conservant ses data dans la session
    s.post(login_url, json={"username": username, "password": password})
    # Act
    response = s.post(submit_url, json={"content": content})
    # vérifier réponse 400 ou nettoyage
    assert response.status_code == 400

def test_submit_valid():
    # TODO: POST /submit avec contenu normal
    # Arrange
    content = "salut"
    submit_url = BASE_URL + "/submit"
    s = requests.Session()  # Session
    # Login user
    username = "user1"
    password = "pass1"
    login_url = BASE_URL + "/login"
    # Login le user en conservant ses data dans la session
    s.post(login_url, json={"username": username, "password": password})
    # Act
    response = s.post(submit_url, json={"content": content})
    # vérifier succès 200
    assert response.status_code == 200

def test_admin_unauthenticated():
    # TODO: accès /admin sans login
    # Arrange
    admin_url = BASE_URL + "/admin"
    # Act
    response = requests.get(admin_url)
    # Assert
    # vérifier 403 ou redirection
    assert response.status_code == 403

def test_admin_nonadmin():
    # TODO: login avec user simple puis accès /admin
    # Arrange
    s = requests.Session()  # Session
    # Login user
    username = "user1"
    password = "pass1"
    login_url = BASE_URL + "/login"
    # Login le user en conservant ses data dans la session
    s.post(login_url, json={"username": username, "password": password})
    admin_url = BASE_URL + "/admin"
    # Act
    response = s.get(admin_url)
    # Assert
    # vérifier 403 ou redirection
    assert response.status_code == 403

def test_admin_admin():
    # TODO: login admin puis accès /admin
    # Arrange
    s = requests.Session()  # Session
    # Login admin
    username = "admin"
    password = "adminpass"
    login_url = BASE_URL + "/login"
    # Login le user en conservant ses data dans la session
    s.post(login_url, json={"username": username, "password": password})
    admin_url = BASE_URL + "/admin"
    # Act
    response = s.get(admin_url)
    # Assert
    # vérifier 200 et message
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome, admin"
