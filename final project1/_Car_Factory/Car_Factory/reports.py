





from micro_scripts.data import orders, factory
def show_report():
    print("\\n--- Gozaresh kolli karkhane ---")
    print("Tedade sefaresh-ha:", len(orders))
    print("Kol khodro tolid shode:", factory["produced_total"])
    print("Kol khodro tahvil shode:", factory["delivered_total"])
    print("Zarfiyat roozane:", factory["daily_capacity"])

    open_orders = 0
    for order in orders:
        if order["status"] != "Tahvil shode":
            open_orders = open_orders + 1

    print("Sefaresh-haye baz:", open_orders)
    print("Daramad:", round(factory["revenue"], 3), "miliard toman")
