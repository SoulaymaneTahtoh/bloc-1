# EXERCICE 1
print(type(a))    # int
print(type(b))    # str
print(type(c))    # float




# exercice 2
    # si on écrit le code sans int, par exemple  Si on entre 5, le resultat sera 55
    # car int convertir le texte en entier
nombre = int(input("Donner un nombre : "))
print(nombre * 2)
# Maitenant si on entre 5, le resultat sera 10





# exercice 3
a = 1
b = 2
a, b = b, a
print("a =", a)  # 2
print("b =", b)  # 1