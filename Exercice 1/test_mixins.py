from document import Document
from facture import Facture

doc = Document("Rapport", "Contenu important")
doc.sauvegarder()
print(doc.to_json())

print()

facture = Facture("F-2025-0000", 150.0)
facture.emettre()

print()

# test d'erreur de validation
try:
    doc_vide = Document("", "Un contenu")
    doc_vide.sauvegarder()
except ValueError as e:
    print("Erreur attrapée :", e)