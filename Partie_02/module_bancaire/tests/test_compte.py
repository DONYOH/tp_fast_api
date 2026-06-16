import pytest
from src.compte import CompteBancaire
from src.exceptions import MontantInvalideError, SoldeInsuffisantError

# --- TESTS DES OPÉRATIONS VALIDES ---

def test_depot_valide_augmente_le_solde():
    # Un dépôt correct doit bien s'ajouter au solde existant.
    compte = CompteBancaire(titulaire="Eric", solde_initial=100.0)
    compte.deposer(50.0)
    assert compte.consulter_solde() == 150.0


def test_retrait_valide_diminue_le_solde():
    # Un retrait correct doit bien se soustraire du solde existant.
    compte = CompteBancaire(titulaire="Eric", solde_initial=100.0)
    compte.retirer(40.0)
    assert compte.consulter_solde() == 60.0


# --- TESTS DES RÈGLES MÉTIER ET ERREURS ---

def test_retrait_superieur_au_solde_declenche_solde_insuffisant():
    #Tenter de retirer plus que le solde disponible doit lever une erreur.
    compte = CompteBancaire(titulaire="Eric", solde_initial=100.0)
    with pytest.raises(SoldeInsuffisantError):
        compte.retirer(150.0)


@pytest.mark.parametrize("montant_interdit", [0, -25.5, "un_texte"])
def test_montant_negatif_nul_ou_invalide_declenche_montant_invalide(montant_interdit):
    #Déposer ou retirer un montant négatif, nul ou non numérique doit être bloqué.
    compte = CompteBancaire(titulaire="Eric", solde_initial=100.0)
    
    # On vérifie que le dépôt bloque
    with pytest.raises(MontantInvalideError):
        compte.deposer(montant_interdit)
        
    # On vérifie que le retrait bloque aussi
    with pytest.raises(MontantInvalideError):
        compte.retirer(montant_interdit)


# --- MARQUEUR PYTEST (SKIP) ---
@pytest.mark.skip(reason="Fonctionnalité de virement inter-comptes prévue pour la v2 du projet.")
def test_virement_vers_autre_compte_bancaire():
    """Test mis de côté temporairement (exigence du sujet)."""
    compte_a = CompteBancaire("Eric", 100)
    compte_b = CompteBancaire("Cyril", 50)
    # Logique fictive non implémentée
    pass