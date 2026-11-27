import json
from datetime import datetime


class Horodatable:
    """Mixin qui affiche un horodatage à chaque action."""

    def horodatage(self, action=""):
        moment = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if action:
            print(f"[LOG {moment}] {action}")
        else:
            print(f"[LOG {moment}] Action effectuée")


class Validable:
    """Mixin qui vérifie que les champs obligatoires sont remplis."""

    champs_obligatoires = ()

    def valider(self):
        for champ in self.champs_obligatoires:
            valeur = getattr(self, champ, None)
            if valeur is None or (isinstance(valeur, str) and not valeur.strip()):
                raise ValueError(f"Le champ '{champ}' est manquant ou vide.")
        print(f"Validation OK pour {self.__class__.__name__}")


class Serializable:
    """Mixin qui transforme l'objet en JSON."""

    def to_json(self):
        donnees = {
            cle: valeur
            for cle, valeur in self.__dict__.items()
            if not cle.startswith("_")
        }
        return json.dumps(donnees, ensure_ascii=False, indent=2)