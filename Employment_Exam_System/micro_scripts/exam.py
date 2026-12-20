





from micro_scripts.run_exam import ejraye_azmoon
from micro_scripts.result import namayeshe_natije
from micro_scripts.data import sakht_etelaat


def shoroo_mojaddad(etelaat):
    etelaat.clear()
    etelaat.update(sakht_etelaat())
    print("Etelaate azmoon ghabli pak shod. Mitavanid azmoon jadid ra shoroo konid.")


def ejraye_entekhab(entekhab, etelaat):
    match entekhab:
        case "1":
            ejraye_azmoon(etelaat)
        case "2":
            namayeshe_natije(etelaat)
        case "3":
            shoroo_mojaddad(etelaat)
        case "4":
            return "khorooj"
        case _:
            print("Gozine eshtebah ast. Lotfan dobare entekhab konid.")

    return "edame"
