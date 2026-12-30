article = input("donner le nom d'araticle :")
prix = float(input("donner le prix :"))
quantité = int(input("donner la quantité d'article :"))
remise = 10

To = prix * quantité
Re = To * remise / 100
Pa =  To - Re

print (f"Total : {To :.2f}")
print (f"Remise : {Re :.2f}")
print (f"A payer : {Pa :.2f}")