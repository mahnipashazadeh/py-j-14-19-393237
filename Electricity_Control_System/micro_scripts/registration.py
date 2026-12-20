





from micro_scripts.inputs import gereftane_adade_sahih


def sabte_masraf(etelaat):
    tedade_mah = gereftane_adade_sahih("Tedad mahha baraye sabt: ", 1)

    for shomare in range(1, tedade_mah + 1):
        print(f"\n--- Sabte masrafe mah {shomare} ---")
        masraf = gereftane_adade_sahih("Masrafe bargh in mah (kWh): ", 0)
        mah = {"shomare": len(etelaat["mahha"]) + 1,"masraf": masraf}

        etelaat["mahha"].append(mah)
        etelaat["majmooe_masraf"] += masraf

    print(f"\n{tedade_mah} mah ba movafaghiat sabt shod.")
