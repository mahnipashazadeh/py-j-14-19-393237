


# Tamame mabalegh be milliard toman hastand.
# Karkhane 20 khodro dar har rooz zarfiyat darad.

cars = [{"id": 1,"name": "Volkswagen Golf","brand": "Volkswagen","price": 1.8,"parts": {"motor": 1, "tire": 4, "glass": 6, "seat": 5, "door": 4, "light": 4}},{"id": 2,"name": "BMW Series 3","brand": "BMW","price": 3.8,"parts": {"motor": 1, "tire": 4, "glass": 6, "seat": 5, "door": 4, "light": 4}},{"id": 3,"name": "Mercedes-Benz C-Class","brand": "Mercedes-Benz","price": 4.2,"parts": {"motor": 1, "tire": 4, "glass": 6, "seat": 5, "door": 4, "light": 4}},{"id": 4,"name": "Audi A4","brand": "Audi","price": 3.9,"parts": {"motor": 1, "tire": 4, "glass": 6, "seat": 5, "door": 4, "light": 4}},{"id": 5,"name": "Porsche Macan","brand": "Porsche","price": 6.5,"parts": {"motor": 1, "tire": 4, "glass": 6, "seat": 5, "door": 4, "light": 4}}]

inventory = {"motor": 30,"tire": 120,"glass": 180,"seat": 150,"door": 120,"light": 120}
part_names = {"motor": "Motor","tire": "Lastik","glass": "Shishe","seat": "Sandali","door": "Dar","light": "Cheragh"}

part_prices = {"motor": 0.12,"tire": 0.015,"glass": 0.01,"seat": 0.018,"door": 0.02,"light": 0.008}
orders = []
factory = {"daily_capacity": 20,"produced_total": 0,"delivered_total": 0,"revenue": 0.0,"parts_cost": 0.0,"salary_cost": 0.0,"other_cost": 0.0,"purchase_cost": 0.0}

salary_per_car = 0.035
other_cost_per_car = 0.025
