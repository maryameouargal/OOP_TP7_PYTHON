import json
from datetime import datetime


class Serializable:
    """Mixin qui transforme l'objet en JSON et inversement."""

    def to_json(self):
        # On exclut les attributs internes (ceux qui commencent par _)
        donnees = {
            cle: valeur
            for cle, valeur in self.__dict__.items()
            if not cle.startswith("_")
        }
        return json.dumps(donnees, ensure_ascii=False, indent=2)

    @classmethod
    def from_json(cls, json_str):
        """Reconstruit un objet à partir d'une chaîne JSON."""
        donnees = json.loads(json_str)
        return cls(**donnees)


class Historisable:
    """Mixin qui garde un historique des états successifs de l'objet."""

    def _init_historique(self):
        # On crée la liste seulement si elle n'existe pas déjà
        if not hasattr(self, "_historique"):
            self._historique = []

    def enregistrer_etat(self):
        self._init_historique()
        instant = datetime.now().strftime("%H:%M:%S")
        # copy() fige l'état au moment de l'appel
        self._historique.append((instant, self.__dict__.copy()))

    def afficher_historique(self):
        self._init_historique()
        if not self._historique:
            print("Aucun état a été enregistré.")
            return
        print(" le Historique des états est")
        for instant, etat in self._historique:
            print(f"[{instant}] {etat}")


class Journalisable:
    """Mixin qui écrit un message de log horodaté."""

    def journaliser(self, message):
        instant = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[Journal {instant}] {message}")