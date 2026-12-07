# 1 & 2. Classification de la température et test des cas limites
temperatures = [-3, 0, 15, 31]

for temperature in temperatures:
    if temperature < 0:
        categorie = "gel"
    elif temperature < 15:
        categorie = "froid"
    elif temperature < 25:
        categorie = "doux"
    else:
        categorie = "chaud"

    print(f"{temperature} °C : {categorie}")

print()

# 3 & 4. Vérification des années bissextiles et test des valeurs demandées
annees = [2024, 1900, 2000]

for annee in annees:
    if (annee % 4 == 0 and annee % 100 != 0) or (annee % 400 == 0):
        statut = "bissextile"
    else:
        statut = "non bissextile"

    print(f"{annee} : {statut}")

