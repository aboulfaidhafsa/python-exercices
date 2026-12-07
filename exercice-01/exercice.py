# 1. Création des variables
produit = "Clavier"
prix_ht = 19.90
quantite = 3
taux_tva = 0.2

# 2. Calcul du total HT puis du total TTC
total_ht = prix_ht * quantite
total_ttc = total_ht * (1 + taux_tva)

# 3. Affichage avec une f-string et arrondi à 2 décimales
print(f"{quantite} x {produit} : {total_ttc:.2f} euros TTC")

# 4. Conversion du prix depuis une chaîne de caractères et nouveau calcul
prix_texte = "19.90"
prix_ht_converti = float(prix_texte)

total_ht = prix_ht_converti * quantite
total_ttc = total_ht * (1 + taux_tva)

print(f"{quantite} x {produit} : {total_ttc:.2f} euros TTC")
