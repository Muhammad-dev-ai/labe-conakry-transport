# Mon analyse - Version 2 - Trouve le moins cher
import csv

with open('donnees.csv') as fichier:
    donnees = list(csv.DictReader(fichier))

print("=== PRIX LABE - CONAKRY ===")
for ligne in donnees:
    print(ligne['transport'], "coute", ligne['prix_gnf'], "GNF")

# On cherche le moins cher
moins_cher = donnees[0]
for ligne in donnees:
    if int(ligne['prix_gnf']) < int(moins_cher['prix_gnf']):
        moins_cher = ligne

print("")
print("LE MOINS CHER EST :", moins_cher['transport'])
print("PRIX :", moins_cher['prix_gnf'], "GNF")