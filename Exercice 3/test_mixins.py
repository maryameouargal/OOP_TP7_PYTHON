from tache import Tache
from projet import Projet

#  Création d'une tâche 
t = Tache("Préparer le rapport", "Version initiale")
print(t)
print()

# Mise à jour de la description 
t.mettre_a_jour("Version corrigée")
t.mettre_a_jour("Version finale validée")
print(t)
print()

# Historique 
t.afficher_historique()
print()

# Test de validation : titre vide 
try:
    Tache("", "Sans titre")
except ValueError as e:
    print("Erreur attrapée :", e)
print()

# Deuxième classe métier : Projet 
p = Projet("Refonte du site")
p.ajouter_tache(t)
p.ajouter_tache(Tache("Rédiger les spécifications"))
print(p)
print()

#  Historique du projet 
p.afficher_historique()