from mixins import Serializable, Historisable, Journalisable


class Contrat(Serializable, Historisable, Journalisable):
    def __init__(self, id, description):
        self.id = id
        self.description = description
        self._init_historique()

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc