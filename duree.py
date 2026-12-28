duree = int(input("Donner la durée :"))

heures = duree // 3600
reste = duree % 3600
minutes = reste // 60
secondes = reste % 60

print(f"{heures} h {minutes:.2f} min {secondes:.2f} s")
