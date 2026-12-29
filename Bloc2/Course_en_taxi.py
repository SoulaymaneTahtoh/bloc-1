prix = int(input("donner le prix du compteur :"))
heure = int(input("Heure (0 à 23) : "))

if prix < 0 or heure < 0 or heure > 23 :
    print ("erreur")
elif heure >= 20 or heure < 6 :
    prix = prix * 1.5 
    print (f"prix a payer est : {prix :.2f} DH")

else :
    print (f"prix a payer est : {prix :.2f} DH")