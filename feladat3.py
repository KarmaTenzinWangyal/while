print("Írj egy programot, amely kiírja a páratlan számokat csökkenő sorrendben 1 és 10 között!")
print("A program kiírja az 1 és 10 közötti páratlan számokat csökkenő sorrendben.")

szam = 10
while szam >= 1:
    if szam % 2 != 0:
        print(szam)
        
    szam = szam - 1

print("Kész a feladat.")