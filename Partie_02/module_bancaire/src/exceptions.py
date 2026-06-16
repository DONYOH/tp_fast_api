class MontantInvalideError(Exception):
    #Exception levée lorsque le montant n'est pas numérique, est nul ou négatif.
    def __init__(self, message="Le montant doit être un nombre strictement positif."):
        self.message = message
        super().__init__(self.message)


class SoldeInsuffisantError(Exception):
    #Exception levée lorsque le retrait dépasse le solde disponible.
    def __init__(self, message="Solde insuffisant pour effectuer cette opération."):
        self.message = message
        super().__init__(self.message)