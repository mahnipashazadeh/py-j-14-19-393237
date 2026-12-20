






def namayesh_sabad(sabad_kharid):
    print("\n--- Sabad Kharid ---")

    if len(sabad_kharid) == 0:
        print("Sabad kharid shoma khali ast.")
    else:
        for kala in sabad_kharid:
            print(kala["name"], "| Tedad:", kala["count"],
                  "| Gheymat:", kala["total"], "toman")
