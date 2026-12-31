def prix_course(c, h):
    if h >= 20 or h < 6 :
        return  c * 1.5
    else :
        return c

assert prix_course (10, 19) == 10
assert prix_course(10, 20) == 15
assert prix_course(10, 5) == 15

print("Tous les tests sont réussis !")
