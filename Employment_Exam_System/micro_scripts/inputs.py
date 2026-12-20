




def gereftane_javab(shomare):
    while True:
        javab = input("Javab shoma (A/B/C/D): ").strip().upper()

        match javab:
            case "A" | "B" | "C" | "D":
                return javab
            case _:
                print("Javab bayad yeki az gozine haye A, B, C ya D bashad.")
