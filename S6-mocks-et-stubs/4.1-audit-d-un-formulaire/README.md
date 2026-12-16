On a 3 endpoints:
* /login : permet de s’authentifier avec un login/mot de passe.
* /submit : formulaire de saisie accessible après authentification.
* /admin : page réservée aux administrateurs.

Installer pytest: `pip install pytest`

Installer requests: `pip install requests` Pour envoyer des requêtes HTTP

Installer Flask : `pip install flask`

*Lancer le serveur Flask*:
Se placer dans le dossier contenant app.py : 
`cd ~/PycharmProjects/ict450-tests-exercices/S6-mocks-et-stubs/4.1-audit-d-un-formulaire`

**lancer le serveur : `python app.py`**
Running on `http://127.0.0.1:5000`
Tester avec : `http://localhost:5000/admin` Réponse en JSON : `"message": "Forbidden"`

On va créer des sessions. (à connaître pour le test aled)
