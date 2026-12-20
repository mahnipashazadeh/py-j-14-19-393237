



from micro_scripts.inputs import gereftane_adad
from micro_scripts.records import sabte_amalkard

hazine_har_mahsool = 50000
gheymate_forosh = 80000


def tolide_mahsool(etelaat):
    tedad = gereftane_adad("Tedad mahsool baraye tolid: ")
    etelaat["mojoodi"] += tedad
    etelaat["kol_tolid"] += tedad
    etelaat["hazine_kol"] += tedad * hazine_har_mahsool
    sabte_amalkard(etelaat, "tolid", tedad)
    print(f"{tedad} mahsool ba movafaghiat tolid shod.")


def foroshe_mahsool(etelaat):
    if etelaat["mojoodi"] == 0:
        print("Anbar khali ast. Emkan forosh vojood nadarad.")
        return

    tedad = gereftane_adad("Tedad mahsool baraye forosh: ")
    if tedad > etelaat["mojoodi"]:
        print(f"Mojoodi kafi nist. Mojoodi feli: {etelaat['mojoodi']}")
        return

    etelaat["mojoodi"] -= tedad
    etelaat["kol_forosh"] += tedad
    etelaat["daramad_kol"] += tedad * gheymate_forosh
    sabte_amalkard(etelaat, "forosh", tedad)
    print(f"Forosh {tedad} mahsool ba movafaghiat anjam shod.")


def namayeshe_mojoodi(etelaat):
    print(f"Mojoodi anbar: {etelaat['mojoodi']} mahsool")


def namayeshe_daramad(etelaat):
    print(f"Daramad kol: {etelaat['daramad_kol']:,} toman")


def namayeshe_hazine(etelaat):
    print(f"Hazine tolid kol: {etelaat['hazine_kol']:,} toman")
