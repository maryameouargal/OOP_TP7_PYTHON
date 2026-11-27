from datetime import datetime
from mixins import ValidationMixin, HistoriqueMixin, JournalisationMixin


class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description=""):
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._init_historique()

        # On valide dès la création
        self.valider()
        self.journaliser(f"Création de la tâche '{self.titre}'")

    def mettre_a_jour(self, nouvelle_description):
        # On enregistre l'ancienne version AVANT de modifier
        self.enregistrer_version()
        self.description = nouvelle_description
        self.journaliser(
            f"Mise à jour de la description de '{self.titre}'"
        )

    def __str__(self):
        return (f"La Tâche '{self.titre}' "
                f"(créée le {self.date_creation}) - "
                f"Description : {self.description}")