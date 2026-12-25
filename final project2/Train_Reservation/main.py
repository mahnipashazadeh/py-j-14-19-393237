



from micro_scripts.menu import show_menu
from micro_scripts.show_trains import show_trains
from micro_scripts.show_seats import show_seats
from micro_scripts.reservation import reserve_ticket
from micro_scripts.tickets import show_tickets
from micro_scripts.cancel_reservation import cancel_ticket
from micro_scripts.data import reservations
def main():
    while True:
        show_menu()
        entekhab = input("Entekhab shoma: ")

        match entekhab:
            case "1":
                show_trains()
            case "2":
                show_seats()
            case "3":
                reserve_ticket()
            case "4":
                show_tickets()
            case "5":
                cancel_ticket()
            case "6":
                print("Majmooe pardakhti: ", sum(ticket["price"] for ticket in reservations), "Toman")
            case "0":
                print("Barname be payan resid.")
                break
            case _:
                print("Entekhab namotabar ast.")

