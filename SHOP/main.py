




from micro_scripts.data import mahsoolat
from micro_scripts.menu import namayesh_menu
from micro_scripts.show_products import namayesh_mahsoolat
from micro_scripts.buy_product import kharid_mahsool
from micro_scripts.show_cart import namayesh_sabad
from micro_scripts.show_wallet import namayesh_kifpool
from micro_scripts.show_summary import namayesh_jam_kharid


kifpool = 500000
sabad_kharid = []

while True:
    namayesh_menu()
    entekhab = input("Entekhab shoma: ")

    match entekhab:
        case "1":
            namayesh_mahsoolat(mahsoolat)

        case "2":
            kifpool = kharid_mahsool(mahsoolat, sabad_kharid, kifpool)

        case "3":
            namayesh_sabad(sabad_kharid)

        case "4":
            namayesh_kifpool(kifpool)

        case "5":
            namayesh_jam_kharid(sabad_kharid)
            print("Az kharid shoma mamnoonim!")
            break

        case _:
            print("Entekhab namotabar ast. Dobare talash konid.")
