



from micro_scripts.data import trains
def show_seats():
    print("\n--- Namayesh sandali-ha ---")
    for train in trains:
        print("\nGhat:", train["id"], "-", train["name"])
        for compartment in train["compartments"]:
            print("Koupe:", compartment["number"], "| Zarfiyat:", compartment["capacity"])
            for i in range(len(compartment["seats"])):
                if compartment["seats"][i]:
                    halat = "Rezerv shode"
                else:
                    halat = "Azad"
                print("Sandali", i + 1, ":", halat)
