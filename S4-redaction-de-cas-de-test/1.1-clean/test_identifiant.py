import pytest
from identifiant import creer_identifiant_utilisateur

def test_identifiant_sans_accent():
    prenom = "Jean"
    nom = "Dupont"

    resultat = creer_identifiant_utilisateur(prenom, nom)
    assert resultat == "jean.dupont"

def test_identifiant_avec_accent_et_espaces():
    prenom = "Élodie"
    nom = "  Le Bris  "

    resultat = creer_identifiant_utilisateur(prenom, nom)
    assert resultat == "elodie.lebris"

def test_identifiant_avec_espaces_autours():
    prenom = "  Jean  "
    nom = "   Valjean"

    resultat = creer_identifiant_utilisateur(prenom, nom)
    assert resultat == "jean.valjean"


def test_identifiant_tout_en_majuscules_et_accent():
    # Arrange
    prenom = "Sébastien"
    nom = "  MARTIN  "

    # Act
    resultat = creer_identifiant_utilisateur(prenom, nom)

    # Assert
    assert resultat == "sebastien.martin"


def test_identifiant_avec_nom_compose():
    # Arrange
    prenom = "Jean-Pierre"
    nom = " De La Tour "

    # Act
    resultat = creer_identifiant_utilisateur(prenom, nom)

    # Assert
    assert resultat == "jean-pierre.delatour"


def test_identifiant_avec_prenom_accentue():
    # Arrange
    prenom = "Zoé"
    nom = "Durand"

    # Act
    resultat = creer_identifiant_utilisateur(prenom, nom)

    # Assert
    assert resultat == "zoe.durand"
