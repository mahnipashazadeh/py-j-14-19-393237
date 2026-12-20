




from micro_scripts.menu import namayesh_menu
from micro_scripts.balance import namayesh_mojoodi
from micro_scripts.deposit import variz
from micro_scripts.withdraw import bardasht
from micro_scripts.transfer import enteghal
from micro_scripts.summary import namayesh_gozaresh


mojoodi = 5000000
shomare_hesab_khod = "123456789"
list_tarakonesh = []

while True:
    namayesh_menu()
    entekhab = input("Entekhab shoma: ")

    match entekhab:
        case "1":
            namayesh_mojoodi(mojoodi)

        case "2":
            mojoodi = variz(mojoodi, list_tarakonesh)

        case "3":
            mojoodi = bardasht(mojoodi, list_tarakonesh)

        case "4":
            mojoodi = enteghal(mojoodi, shomare_hesab_khod, list_tarakonesh)

        case "5":
            namayesh_gozaresh(list_tarakonesh)
            print("Az estefade az ATM mamnoonim.")
            break

        case _:
            print("Entekhab namotabar ast.")
