def factorielle(n):
    s =1
    for n in range (1,n):
        n = n + 1
        s = s * n
    return s 
print (factorielle(0))

def est_carre_parfait(nombre):
    T= nombre ** 0.5
    return T**2 == nombre
print (est_carre_parfait(250))



