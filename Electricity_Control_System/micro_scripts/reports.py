



from micro_scripts.tariff import (gheymate_vahed,mohasebe_hazine_mah,namaye_vaziate_masraf)

def mohasebe_hazine_kol(etelaat):
    if len(etelaat["mahha"]) == 0:
        print("Hanooz masrafi sabt nashode ast.")
        return

    majmooe_hazine = 0

    print("\n========== Gozareshe Hazine ==========")
    for mah in etelaat["mahha"]:
        gheymat, hazine = mohasebe_hazine_mah(mah["masraf"])
        majmooe_hazine += hazine

        print(f"Mahe {mah['shomare']}:")
        print(f"Masraf: {mah['masraf']} kWh")
        print(f"Gheymate har vahed: {gheymat:,} toman")
        print(f"Hazine: {hazine:,} toman")
        print("*" * 34)

    etelaat["majmooe_hazine"] = majmooe_hazine
    print(f"Majmooe hazine: {majmooe_hazine:,} toman")


def namayeshe_vaziate_masraf(etelaat):
    if len(etelaat["mahha"]) == 0:
        print("Hanooz masrafi sabt nashode ast.")
        return

    print("\n****** Vaziat Masraf ******")
    for mah in etelaat["mahha"]:
        vaziate_masraf = namaye_vaziate_masraf(mah["masraf"])
        gheymat = gheymate_vahed(mah["masraf"])

        print(f"Mahe {mah['shomare']}: {mah['masraf']} kWh")
        print(f"Vaziat: {vaziate_masraf}")
        print(f"Gheymate har vahed: {gheymat:,} toman")
        print("**" * 34)

    print(f"Majmooe masraf: {etelaat['majmooe_masraf']} kWh")
