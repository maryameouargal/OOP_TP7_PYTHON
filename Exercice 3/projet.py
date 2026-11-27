from mixins import ValidationMixin, HistoriqueMixin, JournalisationMixin


class Projet(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    """Exemple de deuxième classe métier qui réutilise les mêmes mixins."""

    def __init__(self, titre, taches=None):
        self.titre = titre
        self.description = ""
        self.taches = taches if taches is not None else []
        self._init_historique()

        self.valider()
        self.journaliser(f"Création du projet '{self.titre}'")

    def ajouter_tache(self, tache):
        self.enregistrer_version()
        self.taches.append(tache)
        self.journaliser(
            f"Ajout de la tâche '{tache.titre}' au projet '{self.titre}'"
        )

    def __str__(self):
        return f"Projet '{self.titre}' - {len(self.taches)} tâche(s)"