from mixins import Serializable, Historisable, Journalisable


class Tache(Serializable, Historisable, Journalisable):
    def __init__(self, titre, statut="à faire"):
        self.titre = titre
        self.statut = statut
        self._init_historique()

    def terminer(self):
        self.journaliser(f"Fin de la tâche '{self.titre}'")
        self.enregistrer_etat()
        self.statut = "terminée"