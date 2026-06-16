from src.exceptions import MontantInvalideError, SoldeInsuffisantError

class CompteBancaire:
    def __init__(self, titulaire: str, solde_initial: float = 0.0):
        if solde_initial < 0:
            raise MontantInvalideError("Le solde initial ne peut pas être négatif.")
        self.titulaire = titulaire
        self._solde = float(solde_initial)

    def deposer(self, montant: float) -> float:
        #Dépose un montant strictement positif sur le compte.
        if not isinstance(montant, (int, float)) or montant <= 0:
            raise MontantInvalideError("Le montant du dépôt doit être strictement positif.")
        self._solde += float(montant)
        return self._solde

    def retirer(self, montant: float) -> float:
        #Retire un montant strictement positif si le solde le permet.
        if not isinstance(montant, (int, float)) or montant <= 0:
            raise MontantInvalideError("Le montant du retrait doit être strictement positif.")
        if montant > self._solde:
            raise SoldeInsuffisantError(f"Retrait refusé. Solde disponible : {self._solde} €.")
        self._solde -= float(montant)
        return self._solde

    def consulter_solde(self) -> float:
        #Retourne le solde actuel du compte.
        return self._solde

    def afficher(self) -> dict:
        #Retourne les informations du compte sous forme de dictionnaire.
        return {
            "titulaire": self.titulaire,
            "solde": self._solde
        }