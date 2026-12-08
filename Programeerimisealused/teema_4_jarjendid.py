# 1. Ostunimekiri
# Loo list ['piim', 'leib', 'või']. Lisa lõppu juust, algusesse munad, eemalda või. Sorteeri tähestiku järgi ja väljasta iga toode eraldi real numbriga.

# # tooted = ['piim', 'leib', 'või']
# # print("Algne nimekiri:\n", tooted)
# # tooted.append('juust')
# # print("Nimekiri pärast juustu lisamist:\n", tooted)
# # tooted.insert(0, 'muunad')
# # print("Nimekiri pärast munade lisamist:\n", tooted)
# # tooted.remove('või')
# # print("Nimekiri pärast või emaldamist:\n", tooted)
# # tooted.sort()
# # print("Nimekiri pärast sorteerimist:\n", tooted)

# # for i, tooted in enumerate(tooted, 1):
# #     print(f"{i}. {tooted}")

# 2. Hinded
# Antud on hinnete list. Väljasta hinnete arv, keskmine (kaks komakohta), parim ja halvim hinne ning mitu viit on.

# # hinded = [4, 5, 3, 5, 2, 4, 5]
# # print("Hinned on:", hinded)
# # print("Hinnete arv:", len(hinded))
# # keskmine = sum(hinded) / len(hinded)
# # print("Keskmine hinne: {: .2f}".format(keskmine))
# # print("Parim hinne:", max(hinded))
# # print("Halvim hinne:", min(hinded))
# # print("Viite on:", hinded.count(5))

# 3. Nädalapäev
# Salvesta nädalapäevade nimed listi. Küsi number 1–7 ja väljasta vastav päev ilma if…elif-ahelata, kasutades indeksit. Kontrolli, et number oleks õiges vahemikus.

# # nadalapaevad = ["esmaspäev",
# #                 "teisipäev",
# #                 "kolmapäev",
# #                 "neljapäev",
# #                 "reede",
# #                 "laupäev",
# #                 "pühapäev",]
# # while True:
# #     try:
# #         number = int(input("Sissesta number 1-7: "))
# #         if 1 <= number <= 7:
# #             break
# #         else:
# #             print("Palun sissesta number vahemikus 1-7.")
# #     except ValueError:
# #         print("See ei ole täisarv")
# # print(f"{number}. päev on {nadalapaevad[number - 1]}") #kui sisestatud 2, siis väljasta "2. päev on teisipäev"

# 4. Viis arvu
# Küsi kasutajalt 5 arvu ja salvesta need listi. Väljasta list sisestamise järjekorras, tagurpidi ja kasvavalt sorteerituna.

# # arvud = []
# # for i in range(5):
# #     while True:
# #         try:
# #             arv = float(input(f"Sissesta {i + 1}. arv: "))
# #             arvud.append(arv)
# #             break
# #         except ValueError:
# #             print("See ei ole arv.")
# # print("Sisestatud arvud:", arvud)
# # print("Arvud tagurpidi:", arvud[::-1]) #tagurpidi arvud.reverse()
# # print("Arvud kasvavalt sorteerituna:", sorted(arvud))
# # print("Arvud kasvavalt sorteerituna:", sorted(arvud, reverse=True))


# 5. Paaris ja paaritu
# Loo 10 juhusliku arvuga list (1–100). Jaga arvud kahte uude listi: paarisarvud ja paaritud arvud. Väljasta mõlemad listid ja nende pikkused.

# # from random import *
# # arvud = []
# # for i in range(10):
# #     arvud.append(randint(1, 100))
# # print("Juhuslikud arvud:", arvud)
# # paarisarvud = []
# # paaritud_arvud = []
# # for arv in arvud:
# #     if arv % 2 == 0:
# #         paarisarvud.append(arv)
# # print("Paarisarvud:\n", paarisarvud, "kokku:", len(paarisarvud))
# # print("Paarisarvud:\n", paaritud_arvud, "kokku:", len(paaritud_arvud))

#4.1 töö!!!

while True:
    print("9. Postiindeks")
    print("11. Sorteerimine")
    print("13. Euroopa pealinnad")
    print("15. Võrdse pikkusega sõned")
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
    elif ulesanne == "8":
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
    elif ulesanne == "15":
        # 15. Võrdse pikkusega sõned

        # Muuda kõik loendi sõned sama pikaks. Täida lühemad sõned alakriipsudega _. Järjekorda ei tohi muuta.

        # Antud:

        # ['tamm', 'taevas', 'elevant']
        # ['a', 'aa', 'aaa', 'aaaa', 'aaaaa']
        # ['qweasdqweas', 'q', 'rteww', 'ewqqqqq']
        # Tulemus:

        # ['tamm___', 'taevas_', 'elevant']
        # ['a____', 'aa___', 'aaa__', 'aaaa_', 'aaaaa']
        # ['qweasdqweas', 'q__________', 'rteww______', 'ewqqqqq____']

        loendid = [
            ["tamm", "taevas", "elevant"],
            ["a", "aa", "aaa", "aaaa", "aaaaa"],
            ["qweasdqweas", "q", "rteww", "ewqqqqq"]
        ]

        for sonad in loendid:
            pikim = len(max(sonad, key=len))   #<- Kasutasin ChatGPT abi

            for i in range(len(sonad)):
                while len(sonad[i]) < pikim:
                    sonad[i] += "_"

            print(sonad)

    elif ulesanne == "0":
        break

    else:
        print("Vale valik.") 

#Olen kasutanud ChatGPT abi, näiteks tõlkimiseks ja vihjed kuidas kasutada mõned muutujad või funktsioonid. Aga kirjutasin enamasti ise