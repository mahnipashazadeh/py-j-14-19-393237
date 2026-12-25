



from micro_scripts.data import trains, reservations
from micro_scripts.calculate_price import calculate_price
def find_train(train_id):
    for train in trains:
        if train["id"] == train_id:
            return train
    return None

def reserve_ticket():
    print("\n--- Rezerv bilit ---")
    try:
        train_id = int(input("Shomare ghat: "))
        train = find_train(train_id)

        if train is None:
            print("Ghat peyda nashod.")
            return

        print("Name ghat:", train["name"])
        print("Class:", train["class"])
        print("Gheymat:", train["price"], "Toman")

        compartment_id = int(input("Shomare koupe: "))
        compartment = None

        for item in train["compartments"]:
            if item["number"] == compartment_id:
                compartment = item
                break

        if compartment is None:
            print("In koupe vojood nadarad.")
            return

        print("Sandali haye in koupe:")
        for i in range(len(compartment["seats"])):
            if compartment["seats"][i]:
                print(i + 1, "- Rezerv shode")
            else:
                print(i + 1, "- Azad")

        seat_id = int(input("Shomare sandali: "))

        if seat_id < 1 or seat_id > compartment["capacity"]:
            print("Shomare sandali eshtebah ast.")
            return

        if compartment["seats"][seat_id - 1]:
            print("In sandali ghablan rezerv shode ast.")
            return

        passenger = input("Name mosافر: ")
        if passenger.strip() == "":
            print("Name ra vared konid.")
            return

        price = calculate_price(train, 1)
        print("Hazine bilit:", price, "Toman")
        taeed = input("Baraye nahayi kardan rezerv 'yes' ra vared konid: ")

        if taeed.lower() == "yes":
            compartment["seats"][seat_id - 1] = True
            ticket = {"ticket_id": len(reservations) + 1,"passenger": passenger,"train_id": train["id"],"train_name": train["name"],"compartment": compartment_id,"seat": seat_id,"class": train["class"],"price": price}
            reservations.append(ticket)
            print("Rezerv ba movafaghiat anjam shod.")
            print("Shomare bilit:", ticket["ticket_id"])
        else:
            print("Rezerv lagv shod.")

    except ValueError:
        print("Lotfan adad vared konid.")
