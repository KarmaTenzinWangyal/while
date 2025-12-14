print("Írj egy programot, amely a felhasználó által meghatározott alkalommal írja ki a bekért szöveget!")

szoveg = input("Kérem adja meg a szöveget: ")

while True:
    try:
        darab = int(input("Kérem adja meg, hányszor szeretné kiírni (szám): "))
        if darab >= 0:
            break
        else:
            print("Kérem, pozitív számot adjon meg.")
    except ValueError:
        print("Hibás bevitel. Kérem egész számot adjon meg.")

szamlalo = 0
print(f"A szöveg kiírása {darab} alkalommal:")

while szamlalo < darab:
    print(szoveg)
    szamlalo = szamlalo + 1

print("Kész a feladat.")