




from micro_scripts.data import orders
from micro_scripts.cars import show_cars, find_car
def add_order():
    print("\n Sabte sefaresh ")
    show_cars()

    try:
        car_id = int(input("Code model khodro: "))
        car = find_car(car_id)

        if car is None:
            print("Model peyda nashod.")
            return

        tedad = int(input("Tedad khodro: "))
        if tedad <= 0:
            print("Tedad bayad bishtar az sefr bashad.")
            return

        customer = input("Name moshtari: ").strip()
        if customer == "":
            print("Name moshtari ra vared konid.")
            return

        order = {"id": len(orders) + 1,"customer": customer,"car_id": car["id"],"car_name": car["name"],"price": car["price"],"quantity": tedad,"produced": 0,"delivered": 0,"status": "Sabt shode"}
        orders.append(order)
        print("Sefaresh sabt shod.")
        print("Mablagh kol sefaresh:",
              round(car["price"] * tedad, 3), "miliard toman")

    except ValueError:
        print("Lotfan adad sahih vared konid.")

def show_orders():
    print("\n Liste sefaresh-ha ")
    if len(orders) == 0:
        print("Hich sefareshi vojood nadarad.")
        return

    for order in orders:
        print("*"*16)
        print("Code sefaresh:", order["id"])
        print("Moshtari:", order["customer"])
        print("Model:", order["car_name"])
        print("Tedad:", order["quantity"])
        print("Tolid shode:", order["produced"])
        print("Tahvil shode:", order["delivered"])
        print("Vaziyat:", order["status"])
