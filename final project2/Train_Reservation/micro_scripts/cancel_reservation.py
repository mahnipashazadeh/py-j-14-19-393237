



from micro_scripts.data import trains, reservations
def cancel_ticket():
    print("\n Lagv rezerv -")
    if len(reservations) == 0:
        print("Bilit baraye lagv vojood nadarad.")
        return
    try:
        ticket_id = int(input("Shomare bilit: "))
        ticket_found = None

        for ticket in reservations:
            if ticket["ticket_id"] == ticket_id:
                ticket_found = ticket
                break

        if ticket_found is None:
            print("Bilit peyda nashod.")
            return

        for train in trains:
            if train["id"] == ticket_found["train_id"]:
                for compartment in train["compartments"]:
                    if compartment["number"] == ticket_found["compartment"]:
                        compartment["seats"][ticket_found["seat"] - 1] = False

        reservations.remove(ticket_found)
        print("Bilit ba movafaghiat lagv shod.")

    except ValueError:
        print("Shomare bilit bayad adad bashad.")
