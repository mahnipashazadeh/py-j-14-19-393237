





def namayesh_jam_kharid(sabad_kharid):
    jam_kharid = 0

    for kala in sabad_kharid:
        jam_kharid = jam_kharid + kala["total"]

    print("\nMajmoe kharid haye shoma:", jam_kharid, "toman")
