def valider_mot_de_passe(mdp: str) -> bool:
    """Valide un mot de passe selon les règles attendues par les tests."""
    if not isinstance(mdp, str):
        raise ValueError("Le mot de passe doit être une chaîne de caractères.")

    if len(mdp) < 8:
        raise ValueError("Le mot de passe doit contenir au moins 8 caractères.")

    if not any(char.isupper() for char in mdp):
        raise ValueError("Le mot de passe doit contenir au moins une majuscule.")

    if not any(char.islower() for char in mdp):
        raise ValueError("Le mot de passe doit contenir au moins une minuscule.")

    if not any(char.isdigit() for char in mdp):
        raise ValueError("Le mot de passe doit contenir au moins un chiffre.")

    if any(char.isspace() for char in mdp):
        raise ValueError("Le mot de passe ne doit pas contenir d'espace.")

    return True