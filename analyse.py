# Mon premier code - Analyse Labé-Conakry
import csv

with open('donnees.csv') as fichier:
    donnees = list(csv.DictReader(fichier))

print("=== PRIX LABE - CONAKRY ===")
for ligne in donnees:
    print(ligne['transport'], "coute", ligne['prix_gnf'], "GNF et dure", ligne['duree_heures'], "heures")