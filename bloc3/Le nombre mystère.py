N = 0
i = 0
while N != 37:
    N = int(input("Donner le nombre :")) 
    if N < 37 :
        print ("Trop petit")
    if N > 37 :
        print("Trop grand")
    i = i + 1
    print (f"Bravo, trouvé en {i} essais")