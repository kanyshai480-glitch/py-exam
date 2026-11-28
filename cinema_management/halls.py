def add_hall(halls):
    name = input("Введите название зала: ")
    try:
        rows = int(input("Введите количество рядов: "))
        seats = int(input("Введите количество мест в ряду: "))
        if rows <= 0 or seats <= 0:
            print("Ошибка: числа должны быть больше нуля.")
            return
    except ValueError:
        print("Ошибка: введите целое число.")
        return

    hall_id = 1 if not halls else halls[-1]["id"] + 1
    halls.append({
        "id": hall_id,
        "name": name,
        "rows": rows,
        "seats": seats
    })
    print(f"Кинозал '{name}' успешно добавлен (ID: {hall_id}).")


def show_halls(halls):
    if not halls:
        print("Список кинозалов пуст.")
        return
    print("\n--- Список кинозалов ---")
    for hall in halls:
        total = hall["rows"] * hall["seats"]
        print(f"ID: {hall['id']} | {hall['name']} | Рядов: {hall['rows']}, мест в ряду: {hall['seats']} (всего: {total})")