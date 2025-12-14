print("Írj egy programot, amely kiírja a páros számokat 1 és 10 között!")
print("A program kiírja az 1 és 10 közötti páros számokat.")

szam = 1
while szam <= 10:
    if szam % 2 == 0:
        print(szam)
    
    szam = szam + 1 

print("Kész a feladat.")