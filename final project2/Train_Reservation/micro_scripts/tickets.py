



from micro_scripts.data import reservations
def show_tickets():
    print("\n--- Bilit haye rezerv shode ---")
    if len(reservations) == 0:
        print("Hich biliti sabt nashode ast.")
    else:
        for ticket in reservations:
            print("--------------------------")
            print("Shomare bilit:", ticket["ticket_id"])
            print("Name mos:", ticket["passenger"])
            print("Ghat:", ticket["train_name"])
            print("Class:", ticket["class"])
            print("Koupe:", ticket["compartment"])
            print("Sandali:", ticket["seat"])
            print("Gheymat:", ticket["price"], "Toman")
