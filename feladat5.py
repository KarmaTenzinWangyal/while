print("Írj egy programot, amely a felhasználótól páros számot kér be. Amennyiben a megadott szám páratlan, újra és újra megtörténik az adatbekérés mindaddig, amíg végül páros számot nem ad meg a felhasználó.")
print("Kérem adja meg egy páros számot. Ha páratlan számot ad meg, újra meg kell próbálni.")

bekert_szam = 1

while bekert_szam % 2 != 0:
    try:
       
        bekert_szam_str = input("Kérem, adjon meg egy PÁROS számot: ")
        bekert_szam = int(bekert_szam_str)
        
        if bekert_szam % 2 != 0:
            print(f"A {bekert_szam} páratlan szám. Próbálja újra!")
        
    except ValueError:
        print("Hiba: Ez nem egész szám. Kérem, egész számot adjon meg.")
        bekert_szam = 1 

print(f"{bekert_szam} egy páros szám!")
print("Kész a feladat.")