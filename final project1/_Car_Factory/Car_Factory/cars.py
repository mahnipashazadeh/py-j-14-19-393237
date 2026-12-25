



from micro_scripts.data import cars


def show_cars():
    print("\n--- Model haye almani ---")
    for car in cars:
        print(car["id"], "-", car["name"], "| Gheymat:",
              car["price"], "miliard toman")


def find_car(car_id):
    for car in cars:
        if car["id"] == car_id:
            return car
    return None
