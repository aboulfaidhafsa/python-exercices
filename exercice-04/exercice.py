ventes = [
    {"produit": "café", "prix": 2.5, "quantite": 120},
    {"produit": "thé", "prix": 2.0, "quantite": 80},
    {"produit": "jus", "prix": 3.5, "quantite": 45},
]

# 1. Construire un dictionnaire ca_par_produit : produit -> prix * quantite
ca_par_produit = {
    vente["produit"]: vente["prix"] * vente["quantite"]
    for vente in ventes
}
print(ca_par_produit)

# 2. Calculer le chiffre d'affaires total
total = sum(ca_par_produit.values())
print(f"Total : {total:.2f} euros")

# 3. Trouver le produit qui rapporte le plus
meilleur_produit = max(ca_par_produit, key=ca_par_produit.get)
print(f"Meilleur produit : {meilleur_produit}")