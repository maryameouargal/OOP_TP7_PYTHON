from mixins import Horodatable, Validable, Serializable
class Document(Horodatable, Validable, Serializable):
    champs_obligatoires = ("titre", "contenu")

    def __init__(self, titre, contenu):
        self.titre = titre
        self.contenu = contenu

    def sauvegarder(self):
        self.horodatage("Début de la sauvegarde")
        self.valider()
        print(f"Document '{self.titre}' sauvegardé.")
        self.horodatage("Fin de la sauvegarde")