




from micro_scripts.data import factory


def show_finance():
    print("\\n--- Gozaresh mali ---")
    operating_cost = (factory["parts_cost"]+ factory["salary_cost"]+ factory["other_cost"])
    profit = factory["revenue"] - operating_cost

    print("Daramad az tahvil:", round(factory["revenue"], 3), "miliard toman")
    print("Hazine ghatat masraf shode:", round(factory["parts_cost"], 3))
    print("Hazine hoghoogh:", round(factory["salary_cost"], 3))
    print("Hazine digar:", round(factory["other_cost"], 3))
    print("Majmooe hazine tolid:", round(operating_cost, 3))
    print("Pool kharid ghatat anbar (pardakht shode):",
          round(factory["purchase_cost"], 3))

    if profit > 0:
        print("Sood karkhane:", round(profit, 3), "miliard toman")
    elif profit < 0:
        print("Zian karkhane:", round(abs(profit), 3), "miliard toman")
    else:
        print("Karkhane dar hale sar be sar ast.")
