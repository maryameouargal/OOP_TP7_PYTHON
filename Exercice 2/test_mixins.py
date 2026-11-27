from contrat import Contrat
from tache import Tache

# Contrat 
c = Contrat(1, "Initial")
c.modifier("Révisé")
print(c.to_json())
c.afficher_historique()

print()

# Tâche 
t = Tache("Préparer le rapport")
t.terminer()
print(t.to_json())

print()

#  Reconstruction depuis JSON 
json_contrat = c.to_json()
c2 = Contrat.from_json(json_contrat)
print("Reconstruit :", c2.id, "-", c2.description)