




def kharid_mahsool(mahsoolat, sabad_kharid, kifpool):
    nam_mahsool = input("Nam mahsool ra vared konid: ").strip().lower()

    mahsool_peyda_shod = None

    for mahsool in mahsoolat:
        if mahsool["name"] == nam_mahsool:
            mahsool_peyda_shod = mahsool
            break

    if mahsool_peyda_shod == None:
        print("In mahsool dar foroshgah vojod nadarad.")
        return kifpool

    tedad = 0

    while tedad <= 0:
        vorodi_tedad = input("Tedad morede nazar: ")

        if vorodi_tedad.isdigit():
            tedad = int(vorodi_tedad)

            if tedad <= 0:
                print("Tedad bayad bishtar az sefr bashad.")
        else:
            print("Lotfan yek adad sahih vared konid.")

    gheymat_kol = mahsool_peyda_shod["price"] * tedad

    print("Gheymat kol:", gheymat_kol, "toman")

    if kifpool >= gheymat_kol:
        kifpool = kifpool - gheymat_kol

        mahsool_dar_sabad = False

        for kala in sabad_kharid:
            if kala["name"] == nam_mahsool:
                kala["count"] = kala["count"] + tedad
                mahsool_dar_sabad = True
                break

        if mahsool_dar_sabad == False:
            sabad_kharid.append({
                "name": nam_mahsool,
                "count": tedad,
                "total": gheymat_kol
            })
        else:
            for kala in sabad_kharid:
                if kala["name"] == nam_mahsool:
                    kala["total"] = kala["total"] + gheymat_kol
                    break

        print("Kharid ba movafaghiat anjam shod.")
        print("Mojoodi jadid:", kifpool, "toman")
    else:
        print("Mojoodi kifpool kafi nist.")

    return kifpool
