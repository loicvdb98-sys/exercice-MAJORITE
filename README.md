# Exercice 2 — Vérifier si l'utilisateur est majeur (boucle + ternaire)

## Objectif
Créer un programme qui demande l'âge de l'utilisateur, vérifie que l'entrée est valide grâce à une boucle, puis utilise un opérateur ternaire pour déterminer s'il est majeur ou mineur.

---

##  Fonctionnement

1. Une boucle `while` oblige l'utilisateur à entrer un âge positif.
2. Une fois l'âge valide, un opérateur ternaire détermine :
   - "majeur" si âge ≥ 18
   - "mineur" sinon

---

## Code Python

```python
age = -1

while age < 0:
    age = int(input("Entrez votre âge (nombre positif) : "))
    if age < 0:
        print("Âge invalide, veuillez réessayer.")

statut = "Vous êtes majeur." if age >= 18 else "Vous êtes mineur."

print(statut)
