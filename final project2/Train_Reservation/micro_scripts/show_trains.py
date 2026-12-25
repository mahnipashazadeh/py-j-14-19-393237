







from micro_scripts.data import trains
def show_trains():
    print("\n Ghat-ha ")
    for train in trains:
        print("Shomare:", train["id"])
        print("Name ghat:", train["name"])
        print("Class:", train["class"])
        print("Saat harekat:", train["move_time"])
        print("Gheymat har bilit:", train["price"], "Toman")
        print("Masir: Tehran be Shiraz")
        print("---")
