import random

while True:
    print("Tee valik: ")

    print("1. Sisestatakse 15 arvu. for kasutades")
    print("2. Sisestatakse 15 arvu. while kasutades")
    print("3. Sisestatakse 15 arvu. while True ja break kasutades")
    print("4. Küsi kasutajalt arv A ja leia kõigi naturaalarvude summa vahemikus 1 kuni A. for kasutades")
    print("5. Sisestatakse 8 arvu. for kasutades")
    print("6. Sisestatakse 8 arvu. while kasutades")
    print("7. Arvude ruudud vahemikus 10 kuni 20. for kasutades")
    print("8. Arvude ruudud vahemikus 10 kuni 20. while kasutades")
    print("9. Negatiivsete arvude summa. for kasutades")
    print("10. Klaviatuurilt sisestatakse N arvu. for kasutades")
    print("11. Arvude korrutis 1 kuni N. for kasutades")
    print("12. Korrutustabel. for kasutades")
    print("13. Arvud, mis jaguvad 3-ga, kuid ei jagu 5-ga. for kasutades")
    print("14. Arvude absoluutväärtused. for kasutades")
    print("15. Arvude summa, mis jaguvad 17-ga. for kasutades")

    valik = input("Vali tegevus: ")

    if valik == "0":
        break
    elif valik == "1":
        # 1. Sisestatakse 15 arvu.
        # Määrata, mitu neist on täisarvud.
        # for kasutades
        taisarvud = 0

        for i in range(15):
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv.is_integer():
                    print(f"{arv} on täisarv.")
                    taisarvud += 1
                else:
                    print(f"{arv} ei ole täisarv.")
            except ValueError:
                print("Palun sisestage arv.")

        print(f"Täisarvude arv: {taisarvud}")
    elif valik == "2":
        # while kasutades
        i = 0
        taisarvud = 0

        while i < 15:
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv.is_integer():
                    print(f"{arv} on täisarv")
                    taisarvud += 1
                else:
                    print(f"{arv} ei ole täisarv")
            except ValueError:
                print("Palun sisestage arv.")
            i += 1

        print(f"Täisarvude arv: {taisarvud}")
    elif valik == "3":
        # while True ja break kasutades
        i = 0
        taisarvud = 0

        while True:
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv.is_integer():
                    print(f"{arv} on täisarv")
                    taisarvud += 1
                else:
                    print(f"{arv} ei ole täisarv")
                i += 1
                if i == 15:
                    break
            except ValueError:
                print("Palun sisestage arv.")

        print(f"Täisarvude arv: {taisarvud}")
    elif valik == "4":
        # 2. Naturaalarvude summa vahemikus 1 kuni A.
        # for kasutades
        try:
            A = int(input("Sisesta arv A: "))
            summa = 0

            for i in range(1, A + 1):
                summa += i

            print(f"Summa vahemikus 1 kuni {A} on {summa}.")
        except ValueError:
            print("Palun sisestage täisarv.")
    elif valik == "5":
        # 3. Sisestatakse 8 arvu.
        # Leida nende korrutis (ainult positiivsete arvude puhul).
        korrutis = 1

        for i in range(8):
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv > 0:
                    korrutis *= arv
            except ValueError:
                print("Palun sisestage arv.")

        print(f"Positiivsete arvude korrutis on {korrutis}.")
    elif valik == "6":
        # while kasutades
        korrutis = 1
        i = 0

        while i < 8:
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv > 0:
                    korrutis *= arv
            except ValueError:
                print("Palun sisestage arv.")
            i += 1

        print(f"Positiivsete arvude korrutis on {korrutis}.")
    elif valik == "7":
        # 4. Arvude ruudud vahemikus 10 kuni 20.
        # for kasutades
        for i in range(10, 21):
            print(f"{i} ruut on {i ** 2}")
    elif valik == "8":
        # while kasutades
        i = 10

        while i <= 20:
            print(f"{i}^2 = {i ** 2}")
            i += 1
    elif valik == "9":
        # 5. Negatiivsete arvude summa.
        # N väärtus sisestatakse klaviatuurilt.
        # for kasutades
        N = int(input("Sisesta arvude kogus: "))
        summa = 0

        for i in range(N):
            try:
                arv = float(input(f"{i + 1}. arv: "))
                if arv < 0:
                    summa += arv
            except ValueError:
                print("Palun sisestage arv.")

        print(f"Negatiivsete arvude summa on {summa}.")
    elif valik == "10":
        # 6. Klaviatuurilt sisestatakse N arvu.
        # Negatiivsete, positiivsete ja nullide arv.
        try:
            N = int(input("Sisesta arvude kogus N: "))
            negatiivsed = 0
            positiivsed = 0
            nullid = 0

            for i in range(N):
                try:
                    arv = float(input(f"{i + 1}. arv: "))
                    if arv < 0:
                        negatiivsed += 1
                    elif arv > 0:
                        positiivsed += 1
                    else:
                        nullid += 1
                except ValueError:
                    print("Palun sisestage arv.")

            print(f"Negatiivsete arvude arv: {negatiivsed}")
            print(f"Positiivsete arvude arv: {positiivsed}")
            print(f"Nullide arv: {nullid}")

        except ValueError:
            print("Palun sisestage arv.")


    # Iseseisev töö

    elif valik == "11":
        # Ülesanne 14.
        # Arvude korrutis 1 kuni N.
        # N väärtus genereeritakse juhuslikult.
        #for kasutades
        N = random.randint(1, 10)
        korrutis = 1

        print(f"N = {N}")

        for i in range(1, N + 1):
            korrutis *= i

        print(f"Arvude korrutis on {korrutis}.")
    elif valik == "12":
        # Ülesanne 17.
        # Kasutaja määratud arvu korrutustabel.
        #for kasutades
        arv = int(input("Sisesta arv: "))

        for i in range(1, 10):
            print(f"{arv}*{i}={arv * i}")
    elif valik == "13":
        # Ülesanne 18.
        # Arvud 20 kuni 50.
        # Jaguvad 3-ga, kuid ei jagu 5-ga.
        #for kasutades
        for i in range(20, 51):
            if i % 3 == 0 and i % 5 != 0:
                print(i)
    elif valik == "14":
        # Ülesanne 21.
        # Sisestatakse 10 arvu.
        # Negatiivsed arvud asendatakse absoluutväärtustega.
        #for kasutades
        for i in range(10):
            arv = float(input(f"{i + 1}. arv: "))

            if arv < 0:
                arv = abs(arv)

            print(arv)
    elif valik == "15":
        # Ülesanne 22.
        # Arvude 100 kuni 200 summa.
        # Arvud jaguvad 17-ga.
        #for kasutades
        summa = 0

        for i in range(100, 201):
            if i % 17 == 0:
                summa += i

        print(f"Arvude summa on {summa}.")
