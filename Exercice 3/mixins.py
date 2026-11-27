import copy
from datetime import datetime


class ValidationMixin:
    """Mixin qui vérifie que le titre est renseigné et non vide."""

    def valider(self):
        titre = getattr(self, "titre", None)
        if titre is None or (isinstance(titre, str) and not titre.strip()):
            raise ValueError("Le titre est obligatoire et ne peut pas être vide.")
        return True


class HistoriqueMixin:
    """Mixin qui conserve les anciennes versions de la description."""

    def _init_historique(self):
        # On crée la liste seulement si elle n'existe pas déjà
        if not hasattr(self, "_historique"):
            self._historique = []

    def enregistrer_version(self):
        self._init_historique()
        instant = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # copy.deepcopy fige vraiment l'état (utile si la description devient un objet)
        ancienne_desc = copy.deepcopy(getattr(self, "description", None))
        self._historique.append((instant, ancienne_desc))

    def afficher_historique(self):
        self._init_historique()
        if not self._historique:
            print("Aucune version antérieure enregistrée.")
            return
        print("Le historique des descriptions ")
        for instant, description in self._historique:
            print(f"[{instant}] {description}")


class JournalisationMixin:
    """Mixin qui affiche une trace horodatée des actions."""

    def journaliser(self, action):
        instant = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        nom_classe = self.__class__.__name__
        print(f"[{instant}] [{nom_classe}] {action}")
        