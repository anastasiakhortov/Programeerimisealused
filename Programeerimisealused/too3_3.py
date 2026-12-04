print("*** Arvu uurimine ***")
print()
while True:  # Puudus :
    try:
        arv = abs(int(input("Sisesta täisarv => ")))  # Puudus sulg
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0:  # 0 peab olema arv, mitte tekst
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0  # == peab olema =
    while b > 0:
        number = b % 10  # / peab olema %
        summa += number  # =+ peab olema +=
        if number > suurim:  # < peab olema >
            suurim = number
        b = b // 10
    print("Numbrite summa:", summa)  # Puudus koma
    print("Suurim number:", suurim)
    print()
    b = arv  # Taastame b algväärtuse
    tagurpidi = 0
    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi == arv:  # = peab olema ==
        print("Arv on palindroom")  # Parandasin jutumärgid
    else:  # Puudus koolon
        print("Arv ei ole palindroom")

    # Lisaülesanne
    if summa % 3 == 0:
        print("Arv jagub 3-ga")
    else:
        print("Arv ei jagu 3-ga")