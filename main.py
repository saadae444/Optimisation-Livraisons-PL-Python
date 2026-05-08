from pulp import *

probleme = LpProblem(
    "Optimisation_Livraisons",
    LpMaximize
)
# x1 = nombre de livraisons par vans
# x2 = nombre de livraisons par camions
x1 = LpVariable("Vans", lowBound=0, cat='Integer')
x2 = LpVariable("Camions", lowBound=0, cat='Integer')

# Fonction objectif
# Maximiser le revenu

probleme += 100 * x1 + 180 * x2, "Revenu_Total"

# Nombre de véhicules disponibles
probleme += x1 <= 6
probleme += x2 <= 4
# Carburant disponible
probleme += 10 * x1 + 15 * x2 <= 100
# Chauffeurs disponibles
probleme += x1 + x2 <= 8
# Capacité maximale
probleme += 5 * x1 + 10 * x2 <= 50

probleme.solve()

print("===== RESULTATS =====")

print("Statut :", LpStatus[probleme.status])

print("Nombre optimal de vans :", x1.varValue)

print("Nombre optimal de camions :", x2.varValue)

print("Revenu maximal :", value(probleme.objective), "€")

print("\n===== CONTRAINTES =====")

print("Carburant utilisé :",
      10 * x1.varValue + 15 * x2.varValue, "/ 100 L")

print("Chauffeurs utilisés :",
      x1.varValue + x2.varValue, "/ 8")

print("Capacité utilisée :",
      5 * x1.varValue + 10 * x2.varValue, "/ 50 colis")
