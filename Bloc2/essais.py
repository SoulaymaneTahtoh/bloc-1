# 1
nombre = int(input("Donner un nombre : "))

if nombre % 2 == 0:
    print("pair")
else:
    print("impair")


# 2
age = int(input("donner l'âge :" ))
if age >= 18:
    print("majeur")
else:
    print("mineur")

# 3
note = int(input( "Donner le nmbre :"))
if note >= 10:
    print("passable")
elif note >= 14:
    print("bien")
else:
    print("non admis")

# 16 il nous donne passable car il a passer la premiere condition et nous donne la réponse et ferme le programme

# 4
note = 15

if note >= 0 and note <= 20:
    print("Note valide")

# contraire
if note < 0 or note > 20:
    print("Note invalide")





