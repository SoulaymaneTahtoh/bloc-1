p1 = int(input("donner le première nombre :"))
p2 = int(input("donner le deuxième nombre :"))


if p1 == 0 or p2 == 0 :
    print("produit null")
elif p1 < 0 and p2 < 0 or p1 > 0  and  p2 > 0:
    print("produit positif")
else :
    print("produit négatif")
