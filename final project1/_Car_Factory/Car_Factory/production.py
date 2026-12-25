







from micro_scripts.data import orders, factory, salary_per_car, other_cost_per_car
from micro_scripts.cars import find_car
from micro_scripts.inventory import check_parts, use_parts
def start_production():
    print("\\n--- Shoroo tolid ---")
    available_orders = []

    for order in orders:
        if order["produced"] < order["quantity"]:
            available_orders.append(order)

    if len(available_orders) == 0:
        print("Sefaresh amade baraye tolid vojood nadarad.")
        return

    for order in available_orders:
        print("Sefaresh", order["id"], "-", order["customer"],"-", order["car_name"], "- Baghi mande:",order["quantity"] - order["produced"])

    try:
        order_id = int(input("Code sefaresh baraye tolid: "))
        selected =[]

        for order in available_orders:
            if order["id"] == order_id:
                selected = order
                break

        if selected is None:
            print("Sefaresh peyda nashod.")
            return

        tedad = int(input("Tedad tolid dar in nobat: "))
        baghi = selected["quantity"] - selected["produced"]

        if tedad <= 0:
            print("Tedad bayad bishtar az sefr bashad.")
            return
        if tedad > baghi:
            print("Tedad az sefaresh baghimande bishtar ast.")
            return
        if tedad > factory["daily_capacity"]:
            print("Zarfiyat tolid dar har rooz 20 khodro ast.")
            return

        car = find_car(selected["car_id"])
        if not check_parts(car, tedad):
            print("Tolid anjam nashod. Aval ghatat ra tamin konid.")
            return

        parts_cost = use_parts(car, tedad)
        salary_cost = salary_per_car * tedad
        other_cost = other_cost_per_car * tedad

        selected["produced"] = selected["produced"] + tedad
        factory["produced_total"] = factory["produced_total"] + tedad
        factory["parts_cost"] = factory["parts_cost"] + parts_cost
        factory["salary_cost"] = factory["salary_cost"] + salary_cost
        factory["other_cost"] = factory["other_cost"] + other_cost

        if selected["produced"] == selected["quantity"]:
            selected["status"] = "Tolid kamel"
        else:
            selected["status"] = "Dar hale tolid"

        print("Tolid ba movafaghiat anjam shod.")
        print("Hazine ghatat:", round(parts_cost, 3), "miliard toman")
        print("Hazine hoghoogh:", round(salary_cost, 3), "miliard toman")
        print("Hazine digar:", round(other_cost, 3), "miliard toman")

    except ValueError:
        print("Lotfan adad sahih vared konid.")
