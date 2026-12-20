



from datetime import date


def sabte_amalkard(etelaat, noe, tedad):
    emrooz = date.today().isoformat()

    for sabt in etelaat["gozaresh"]:
        if sabt["tarikh"] == emrooz:
            sabt[noe] += tedad
            return

    sabt_jadid = {"tarikh": emrooz,"tolid": 0,"forosh": 0}
    sabt_jadid[noe] = tedad
    etelaat["gozaresh"].append(sabt_jadid)


def namayeshe_gozaresh_haft_rooz(etelaat):
    emrooz = date.today()
    roozha = []

    for shomare in range(6, -1, -1):
        tarikh = emrooz.fromordinal(emrooz.toordinal() - shomare)
        roozha.append({"tarikh": tarikh.isoformat(),"tolid": 0,"forosh": 0})

    for sabt in etelaat["gozaresh"]:
        for rooz in roozha:
            if sabt["tarikh"] == rooz["tarikh"]:
                rooz["tolid"] += sabt["tolid"]
                rooz["forosh"] += sabt["forosh"]

    print("\n Gozaresh 7 Rooze Factory")
    for rooz in roozha:
        daramad = rooz["forosh"] * 80000
        hazine = rooz["tolid"] * 50000
        sood = daramad - hazine
        print(f"Tarikh: {rooz['tarikh']}")
        print(f"Tolid: {rooz['tolid']} | Forosh: {rooz['forosh']}")
        print(f"Daramad: {daramad:,} toman")
        print(f"Hazine: {hazine:,} toman")
        print(f"Sood/Zian: {sood:,} toman")
        print("**" * 35)
