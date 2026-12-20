




def gereftan_mablagh_bardasht():
    while True:
        voroodi = input("Mablagh bardasht ra vared konid: ")

        if voroodi.isdigit():
            mablagh = int(voroodi)

            if mablagh > 0:
        

        print("Mablagh bayad yek adad mosbat bashad.")


def bardasht(mojoodi, list_taresh):
    mablagh = gereftan_mablagh_bardasht()

    if mablagh > mojoodi:
        print("Mojoodi hesab kafi nist.")
    else:
        mojoodi = mojoodi - mablagh

        list_taresh.append({
            "noe": "Bardasht",
            "mablagh": mablagh
        })

        print("Bardasht ba movafaghiat anjam shod.")
        print("Mojoodi jadid:", mojoodi, "toman")

    return mojoodi
