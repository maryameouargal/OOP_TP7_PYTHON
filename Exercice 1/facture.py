from mixins import Horodatable, Validable, Serializable

class Facture(Horodatable, Validable, Serializable):
    champs_obligatoires = ("numero", "montant")

    def __init__(self, numero, montant):
        self.numero = numero
        self.montant = montant

    def emettre(self):
        self.horodatage(f"Émission de la facture {self.numero}")
        self.valider()
        print(f"Facture {self.numero} émise pour {self.montant} €.")