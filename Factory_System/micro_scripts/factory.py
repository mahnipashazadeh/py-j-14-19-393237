



from micro_scripts.operations import (tolide_mahsool,foroshe_mahsool,namayeshe_mojoodi,namayeshe_daramad,namayeshe_hazine)
from micro_scripts.records import namayeshe_gozaresh_haft_rooz


def namayeshe_sood_zian(etelaat):
    sood = etelaat["daramad_kol"] - etelaat["hazine_kol"]
    if sood > 0:
        vaziat = "Sood"
    elif sood < 0:
        vaziat = "Zian"
    else:
        vaziat = "Sarbese"
    print(f"Vaziat karkhane: {vaziat}")
    print(f"Mablagh: {abs(sood):,} toman")


def ejraye_entekhab(entekhab, etelaat):
    match entekhab:
        case "1":
            tolide_mahsool(etelaat)
        case "2":
            foroshe_mahsool(etelaat)
        case "3":
            namayeshe_mojoodi(etelaat)
        case "4":
            namayeshe_daramad(etelaat)
            namayeshe_sood_zian(etelaat)
        case "5":
            namayeshe_hazine(etelaat)
            namayeshe_sood_zian(etelaat)
        case "6":
            namayeshe_gozaresh_haft_rooz(etelaat)
        case "7":
            return "khorooj"
        case _:
            print("Gozine eshtebah ast. Lotfan dobare entekhab konid.")

    return "edame"
