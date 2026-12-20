



def gereftan_shomare_hesab():
    while True:
        shomare_hesab = input("Shomare hesab maghsad ra vared konid: ").strip()

        if shomare_hesab.isdigit() and len(shomare_hesab) >= 6:
            return shomare_hesab

        print("Shomare hesab bayad adad va kamel bashad.")


def gereftan_mablagh_enteghal():
    while True:
        voroodi = input("Mablagh enteghal ra vared konid: ")

        if voroodi.isdigit():
            mablagh = int(voroodi)

            if mablagh > 0:
                return mablagh

        print("Mablagh bayad yek adad mosbat bashad.")


def enteghal(mojoodi, shomare_hesab_khod, list_taresh):
    shomare_hesab_maghsad = gereftan_shomare_hesab()

    if shomare_hesab_maghsad == shomare_hesab_khod:
        print("Nemitanid be hesab khodetan pool enteghal dahid.")
        return mojoodi

    mablagh = gereftan_mablagh_enteghal()

    if mablagh > mojoodi:
        print("Mojoodi hesab kafi nist.")
    else:
        mojoodi = mojoodi - mablagh

        list_taesh.append({
            "noe": "Enteghal",
            "hesab_maghsad": shomare_hesab_maghsad,
            "mablagh": mablagh
        })

        print("Enteghal ba movafaghiat anjam shod.")
        print("Shomare hesab maghsad:", shomare_hesab_maghsad)
        print("Mojoodi jadid:", mojoodi, "toman")

    return mojoodi
