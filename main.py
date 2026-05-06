# Boucle pour obtenir un âge valide
age = -1

while age < 0:
    age = int(input("Entrez votre âge (nombre positif) : "))
    if age < 0:
        print("Âge invalide, veuillez réessayer.")

# Opérateur ternaire
statut = "Vous êtes majeur." if age >= 18 else "Vous êtes mineur."

print(statut)
