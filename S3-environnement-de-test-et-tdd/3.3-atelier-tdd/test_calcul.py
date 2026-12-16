import pytest
from calcul.py import calculerPrixAvecRemise

# 1. test de base
def test_remise_10_pourcent_sur_200():
    # Arrange
    totalHT = 200
    remise = 10
    # Act
    result = calculerPrixAvecRemise(totalHT, remise)
    # Assert
    assert result == 180