



from micro_scripts.data import sakht_etelaat
from micro_scripts.menu import namayeshe_menu
from micro_scripts.system import ejraye_entekhab


def main():
    etelaat = sakht_etelaat()

    while True:
        namayeshe_menu()
        entekhab = input("Gozine morede nazar ra vared konid: ").strip()
        natije = ejraye_entekhab(entekhab, etelaat)

        if natije == "khorooj":
            print("Az estefade az Electricity Control System mamnoonim. Khodahafez!")
            break


