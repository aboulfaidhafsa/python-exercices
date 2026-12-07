temperatures = [12.5, 14, 9.5, 17, 21, 19.5, 11]

# 1. Moyenne arrondie à 2 décimales, minimum et maximum
moyenne = sum(temperatures) / len(temperatures)
minimum = min(temperatures)
maximum = max(temperatures)

print(f"Moyenne : {moyenne:.2f}")
print(f"Min : {minimum} / Max : {maximum}")

# 2. Compter avec une boucle les jours au-dessus de 15 °C
jours_chauds = 0
for temp in temperatures:
    if temp > 15:
        jours_chauds += 1

print(f"Jours > 15 °C : {jours_chauds}")

# 3. Construire la liste en Fahrenheit : f = c * 9 / 5 + 32
fahrenheit = [c * 9 / 5 + 32 for c in temperatures]
print(f"Fahrenheit : {fahrenheit}")

# 4. Afficher chaque jour avec enumerate : « Jour 1 : 12.5 °C »
for index, temp in enumerate(temperatures, start=1):
    print(f"Jour {index} : {temp} °C")