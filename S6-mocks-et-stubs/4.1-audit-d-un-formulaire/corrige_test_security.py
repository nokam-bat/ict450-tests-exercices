import requests

BASE = "http://127.0.0.1:5000"

def test_login_success():
    r = requests.post(f"{BASE}/login", json={"username": "admin", "password": "adminpass"})
    assert r.status_code == 200
    assert "Login successful" in r.text

def test_login_failure():
    r = requests.post(f"{BASE}/login", json={"username": "admin", "password": "wrong"})
    assert r.status_code == 401
    assert "Login failed" in r.text

def test_xss_injection():
    payload = '<script>alert("XSS")</script>'
    r = requests.post(f"{BASE}/submit", data={"comment": payload})
    assert payload in r.text  # ❌ Signale que le script est exécuté ou reflété sans échappement

def test_admin_access_without_login():
    r = requests.get(f"{BASE}/admin")
    assert r.status_code == 403
    assert "Accès refusé" in r.text
