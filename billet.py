montant = int(input("Montant : "))

# Pieces 50
billet50 = montant // 50
montant = montant % 50

# Pieces 20
billet20 = montant // 20
montant = montant % 20

# Pieces 10
piece10 = montant // 10
montant = montant % 10

# Pieces 5
piece5 = montant // 5
montant = montant % 5

# Pieces 2
piece2 = montant // 2
montant = montant % 2

# Pieces 1
piece1 = montant

print("Billets de 50 :", billet50)
print("Billets de 20 :", billet20)
print("Pieces de 10 :", piece10)
print("Pieces de 5 :", piece5)
print("Pieces de 2 :", piece2)
print("Pieces de 1 :", piece1)