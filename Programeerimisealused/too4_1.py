while True:
    print("9. Postiindeks")
    print("11. Sorteerimine")
    print("13. Euroopa pealinnad")
    print("0. Lõpeta")

    ulesanne = input("Vali ülesanne: ")

    if ulesanne == "9":

        # 9. Postiindeks

        # Eesti postiindeksis on 5 numbrit. Esimene number näitab piirkonda:

        # 1. number    Piirkond
        # 1 Tallinn
        # 2 Narva, Narva-Jõesuu
        # 3 Kohtla-Järve
        # 4 Ida-Virumaa, Lääne-Virumaa, Jõgevamaa
        # 5 Tartu linn
        # 6 Tartumaa, Põlvamaa, Võrumaa, Valgamaa
        # 7 Viljandimaa, Järvamaa, Harjumaa, Raplamaa
        # 8 Pärnumaa
        # 9 Läänemaa, Hiiumaa, Saaremaa
        # Kontrolli kasutaja sisestatud postiindeksit ja näita, millisesse piirkonda see kuulub. Erireegel:

        # Tallinn, Narva, Kohtla-Järve → „Mine merre!“
        # teised → „Mine metsa!“

        linnad = ["Tallinn",
                  "Narva, Narva-Jõesuu",
                  "Kohtla-Järve",
                  "Ida-Virumaa, Lääne-Virumaa, Jõgevamaa",
                  "Tartu linn",
                  "Tartumaa, Põlvamaa, Võrumaa, Valgamaa",
                  "Viljandimaa, Järvamaa, Harjumaa, Raplamaa",
                  "Pärnumaa",
                  "Läänemaa, Hiiumaa, Saaremaa"]

        while True:
            try:
                postiindeks = int(input("Sisesta postiindeks: "))
                if 10000 <= postiindeks <= 99999:
                    break
                else:
                    print("Vale postiindeks.")
            except ValueError:
                print("See ei ole täisarv")

        esimene = postiindeks // 10000
        print(f"{postiindeks}: {linnad[esimene - 1]}")
        if 1 <= esimene <= 3:
            print("Mine merre!")
        else:
            print("Mine metsa!")
    elif valik == "8":
        # 8. Nimed
        # Küsi kasutajalt viis nime.
        # Salvesta nimed loendisse ja kuva need tähestiku järjekorras.
        # Kuva viimasena lisatud nimi.
        # Lisa võimalus nimekirjas olevaid nimesid muuta.

        nimed = []

        for i in range(5):
            nimi = input(f"Sisesta {i + 1}. nimi: ")
            nimed.append(nimi)

        viimane = nimed[-1]

        nimed.sort()
        print("Nimed tähestiku järjekorras:", nimed)
        print("Viimasena lisatud nimi:", viimane)

        nimi = input("Millist nime soovid muuta? ")

        if nimi in nimed:
            i = nimed.index(nimi)
            nimed[i] = input("Sisesta uus nimi: ")
            nimed.sort()
            print(nimed)
        else:
            print("Nime ei leitud.")
    elif ulesanne == "11":

        # 11. Sorteerimine

        # Sorteeri arvude loend absoluutväärtuse järgi:

        # kasvavalt
        # või kahanevalt

        arvud = [5, -12, 3, -1, 8, -4]

        print("1. Kasvavalt")
        print("2. Kahanevalt")

        valik = int(input("Tee valik: "))

        if valik == 1:
            print(sorted(arvud,key=abs))
        elif valik == 2:
            print(sorted(arvud,key=abs,reverse=True))
        else:
            print("Vale valik.")
    elif ulesanne == "13":

        # # 13. Euroopa pealinnad

        # # Loo vähemalt 10 pealinnaga loend. Programm peab:

        # # kuvama iga linna eraldi,
        # # sorteerima linnad tähestiku järgi,
        # # lisama kaks kasutaja sisestatud pealinna,
        # # sorteerima uuesti,
        # # kuvama linnad veeruna koos järjekorranumbritega,
        # # kuvama kokkuvõtte: „Meie loendis on X Euroopa pealinna.“

        pealinnad = ["Tallinn",
                     "Riia",
                     "Vilnius",
                     "Helsingi",
                     "Stockholm",
                     "Oslo",
                     "Kopenhaagen",
                     "Berliin",
                     "Pariis",
                     "Rooma"]

        for linn in pealinnad:
            print(linn)

        pealinnad.sort()
        print("Pealinnad tähestiku järjekorras:", pealinnad)

        for i in range(2):
            linn = input(f"Sisesta {i + 1}. pealinn: ")
            pealinnad.append(linn)

        pealinnad.sort()

        for i, linn in enumerate(pealinnad, 1):
            print(f"{i}. {linn}")

        print(f"Meie loendis on {len(pealinnad)} Euroopa pealinna.")
    elif ulesanne == "0":
        break

    else:
        print("Vale valik.")