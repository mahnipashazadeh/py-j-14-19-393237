



def gereftan_mablagh():
    while True:
        voroodi = input("Mablagh variz ra vared konid: ")

        if voroodi.isdigit():
            mablagh = int(voroodi)

            if mablagh > 0:
                return mablagh

        print("Mablagh bayad yek adad mosbat bashad.")


def variz(mojoodi, list_taresh):
    mablagh = gereftan_mablagh()
    mojoodi = mojoodi + mablagh

    list_taresh.append({"noe": "Variz","mablagh": mablagh})

    print("Variz ba movafaghiat anjam shod.")
    print("Mojoodi jadid:", mojoodi, "toman")
    return mojoodi
