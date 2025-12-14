import random

print("Írj egy programot, amely [1;12] intervallumon állít elő 20 darab véletlenszámot! A képernyőre kizárólag csak a 3-mal oszthatóakat írja ki, és a végén informálja a felhasználót arról is, hány darab ilyen szám volt.")
print("A program 20 véletlenszámot generál 1 és 12 között. Csak a 3-mal oszthatóakat írja ki.")

osszes_generalt = 20
szamlalo = 0
oszthato_darab = 0

print("Találatok:")

while szamlalo < osszes_generalt:
    veletlen_szam = random.randint(1, 12)

    if veletlen_szam % 3 == 0:
        print(f"  Talált: {veletlen_szam}")
        oszthato_darab = oszthato_darab + 1
        
    szamlalo = szamlalo + 1
    
print(f"{oszthato_darab} darab 3-al osztható szám volt.")

print("A program befejeződött.")