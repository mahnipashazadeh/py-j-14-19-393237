




from micro_scripts.menu import show_menu
from micro_scripts.orders import add_order, show_orders
from micro_scripts.production import start_production
from micro_scripts.assembly_line import show_assembly_line
from micro_scripts.inventory import show_inventory, buy_parts
from micro_scripts.delivery import deliver_order
from micro_scripts.finance import show_finance
from micro_scripts.reports import show_report
def main():
    while True:
        show_menu()
        entekhab = input("Entekhab shoma: ")

        match entekhab:
            case "1":
                add_order()
            case "2":
                show_orders()
            case "3":
                start_production()
            case "4":
                show_assembly_line()
            case "5":
                show_inventory()
            case "6":
                buy_parts()
            case "7":
                deliver_order()
            case "8":
                show_finance()
            case "9":
                show_report()
            case "0":
                print("Barname be payan resid.")
                break
            case _:
                print("Entekhab namotabar ast.")



