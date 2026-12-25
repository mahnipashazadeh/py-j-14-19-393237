

from micro_scripts.data import orders, factory


def deliver_order():
    print("\n Tahvil sefaresh ")
    ready_orders = []

    for order in orders:
        ready = order["produced"] - order["delivered"]
        if ready > 0:
            ready_orders.append(order)

    if len(ready_orders) == 0:
        print("Khodro amade baraye tahvil vojood nadarad.")
        return

    for order in ready_orders:
        print("Sefaresh:", order["id"], "| Moshtari:", order["customer"],
              "| Model:", order["car_name"],
              "| Amade tahvil:", order["produced"] - order["delivered"])

    try:
        order_id = int(input("Code sefaresh: "))
        selected = None

        for order in ready_orders:
            if order["id"] == order_id:
                selected = order
                break

        if selected is None:
            print("Sefaresh peyda nashod ya khodro amade nist.")
            return

        tedad = int(input("Tedad tahvil: "))
        ready = selected["produced"] - selected["delivered"]

        if tedad <= 0 or tedad > ready:
            print("Tedad tahvil eshtebah ast.")
            return

        income = tedad * selected["price"]
        selected["delivered"] = selected["delivered"] + tedad
        factory["revenue"] = factory["revenue"] + income
        factory["delivered_total"] = factory["delivered_total"] + tedad

        if selected["delivered"] == selected["quantity"]:
            selected["status"] = "Tahvil shode"
        else:
            selected["status"] = "Tolid ya tahvil dar hale anjam"

        print("Tahvil anjam shod.")
        print("Daramad sabt shode:", round(income, 3), "miliard toman")

    except ValueError:
        print("Lotfan adad sahih vared konid.")
