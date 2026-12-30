#1
total = 0 
p = int(input("donne p :"))
r = int(input("donne r :"))
for n in range (p,r):
    total = total + 1
    print("tour", n, "total", total)

#2
n = 1
while n<= 3:
    print("n à la sortie :", n)

# Si on enlève l’instruction n = n + 1 la variable n garde toujours la valeur 1
# Donc la condition n <= 5 reste toujours vraie Le programme affiche le nombre 1 en boucle infinie.



#3
for n in range(1, 10):
    if n == 4:
        continue
    if n == 8:
        break
    print(n)
 

#4
while True :
    mot = input("donner le mot :")
    if mot == "stop" :
        break 
    print (mot)
print("programme arrêter")