


from micro_scripts.data import inventory, part_names, part_prices, factory
def show_inventory():
    print("\\n--- Anbar ghatat ---")
    for part in inventory:
        print(part_names[part], ":", inventory[part])

def check_parts(car, tedad):
    for part in car["parts"]:
        niyaz = car["parts"][part] * tedad
        if inventory[part] < niyaz:
            print("Ghat'e kafi nist:", part_names[part])
            print("Mojoodi:", inventory[part], "| Niaz:", niyaz)
            
    
def use_parts(car, tedad):
    total_cost = 0
    for part in car["parts"]:
        niyaz = car["parts"][part] * tedad
        inventory[part] = inventory[part] - niyaz
        total_cost = total_cost + (niyaz * part_prices[part])
    return total_cost

def buy_parts():
    print("\\n Kharid ghatat ")
    for part in inventory:
        print(part, "-", part_names[part], "| Gheymat har vahed:",
              part_prices[part], "miliard toman")

    part = input("Code ghat'e morede nazar (motor/tire/glass/seat/door/light): ").lower()

    if part not in inventory:
        print("Code ghat'e eshtebah ast.")
        return

    try:
        tedad = int(input("Tedad baraye kharid: "))
        if tedad <= 0:
            print("Tedad bayad bishtar az sefr bashad.")
            return

        cost = tedad * part_prices[part]
        inventory[part] = inventory[part] + tedad
        factory["purchase_cost"] = factory["purchase_cost"] + cost
        print("Kharid anjam shod. Hazine pardakhti:",
              round(cost, 3), "miliard toman")
    except ValueError:
        print("Lotfan tedad ra ba adad vared konid.")
