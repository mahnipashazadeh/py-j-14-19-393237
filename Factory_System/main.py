



from micro_scripts.menu import namayeshe_menu
from micro_scripts.factory import ejraye_entekhab
from micro_scripts.data import sakht_etelaate_factory


def main():
    etelaat = sakht_etelaate_factory()

    while True:
        namayeshe_menu()
        entekhab = input("Lotfan yek gozine ra entekhab konid: ")

        natije = ejraye_entekhab(entekhab, etelaat)

        if natije == "khorooj":
            print("Az estefade az Factory System mamnoonim. Khodahafez!")
            break



