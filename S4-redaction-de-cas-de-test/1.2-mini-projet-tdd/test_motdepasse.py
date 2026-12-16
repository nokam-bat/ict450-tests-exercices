import pytest
from validation import valider_mot_de_passe

# mot de passe valide
def test_valider_mot_de_passe():
    mdp = "Miaou444"
    result = valider_mot_de_passe(mdp)
    assert result == True


# mot de passe trop court
def test_valider_mot_de_passe_trop_court():
    mdp = "Miaou4"
    with pytest.raises(ValueError):
        valider_mot_de_passe(mdp)

# sans majuscule
def test_valider_mot_de_passe_sans_majuscule():
    mdp = "miaou444"
    with pytest.raises(ValueError):
        valider_mot_de_passe(mdp)

# sans chiffre
def test_valider_mot_de_passe_sans_chiffre():
    mdp = "Miaoumiaou"
    with pytest.raises(ValueError):
        valider_mot_de_passe(mdp)

# avec un espace
def test_valider_mot_de_passe_avec_espace():
    mdp = "Mi aou444"
    with pytest.raises(ValueError):
        valider_mot_de_passe(mdp)

# vide ou avec caractères spéciaux uniquement
def test_mot_de_passe_sans_string():
    mdp = "44444444"
    with pytest.raises(ValueError):
        valider_mot_de_passe(mdp)