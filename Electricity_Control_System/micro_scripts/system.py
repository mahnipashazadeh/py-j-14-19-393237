




from micro_scripts.registration import sabte_masraf
from micro_scripts.reports import (
    mohasebe_hazine_kol,
    namayeshe_vaziate_masraf)


def ejraye_entekhab(entekhab, etelaat):
    match entekhab:
        case "1":
            sabte_masraf(etelaat)
        case "2":
            mohasebe_hazine_kol(etelaat)
        case "3":
            namayeshe_vaziate_masraf(etelaat)
        case "4":
            return "khorooj"
        case _:
            print("Gozine eshtebah ast. Lotfan dobare entekhab konid.")

    return "edame"
