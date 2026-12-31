# 1
# Car Une fonction sans return renvoie None ,print montre une valeur à l’écran


#2
# def double(x):
#     return x * 2
# assert double (0) == 10
# assert double (4) == 8
# assert double (-1) == -2
# print("tout va bien")

# AssertionError

#3
def mention(note):
    if note >= 16:
        return "Très Bien"
    elif note >= 14:
        return "Bien"
    elif note >= 12:
        return "Assez Bien"
    elif note >= 10:
        return "Passable"
    else :
        return "insuffisant"
print(mention(18))
print(mention(15))
print(mention(8))
print(mention(12))