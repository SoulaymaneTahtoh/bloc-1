h = int(input("Donner le nmbre d'étoile :" ))
for i in range (h):
    print((" " * (h-i)) + ("*" * 2*i) + "*")