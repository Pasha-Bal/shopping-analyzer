import json
import os
from datetime import datetime, timedelta

# Список покупок
purchases = []

# Файл для хранения данных
FILE_NAME = "purchases.json"


# =====================================
# ДОБАВЛЕНИЕ ПОКУПКИ
# =====================================
def add_purchase():
    name = input("Введите название товара: ")
    price = float(input("Введите цену: "))
    category = input("Введите категорию: ")
    date = input("Введите дату (ГГГГ-ММ-ДД): ")

    purchase = {
        "name": name,
        "price": price,
        "category": category,
        "date": date
    }

    purchases.append(purchase)

    print("Покупка успешно добавлена!")


# =====================================
# ПРОСМОТР ПОКУПОК
# =====================================
def view_purchases():

    if not purchases:
        print("Список покупок пуст.")
        return

    print("\nСписок покупок:")

    for i, purchase in enumerate(purchases, start=1):
        print(
            f"{i}. "
            f"{purchase['name']} | "
            f"{purchase['category']} | "
            f"{purchase['price']} ₽ | "
            f"{purchase['date']}"
        )


# =====================================
# ОБЩАЯ СУММА РАСХОДОВ
# =====================================
def total_spent():

    total = sum(
        purchase["price"]
        for purchase in purchases
    )

    print(f"Общая сумма расходов: {total} ₽")


# =====================================
# РАСХОДЫ ПО КАТЕГОРИЯМ
# =====================================
def spent_by_category():

    categories = {}

    for purchase in purchases:

        category = purchase["category"]

        if category not in categories:
            categories[category] = 0

        categories[category] += purchase["price"]

    if not categories:
        print("Нет данных.")
        return

    print("\nРасходы по категориям:")

    for category, amount in categories.items():
        print(f"{category}: {amount} ₽")


# =====================================
# РАСХОДЫ ЗА ПЕРИОД
# =====================================
def spent_by_period():

    print("\n1 - За день")
    print("2 - За неделю")
    print("3 - За месяц")

    choice = input("Выберите период: ")

    today = datetime.now()

    total = 0

    for purchase in purchases:

        purchase_date = datetime.strptime(
            purchase["date"],
            "%Y-%m-%d"
        )

        if choice == "1":

            if purchase_date.date() == today.date():
                total += purchase["price"]

        elif choice == "2":

            if purchase_date >= today - timedelta(days=7):
                total += purchase["price"]

        elif choice == "3":

            if purchase_date >= today - timedelta(days=30):
                total += purchase["price"]

    print(f"Расходы за выбранный период: {total} ₽")


# =====================================
# СОХРАНЕНИЕ ДАННЫХ
# =====================================
def save_data():

    try:

        with open(
            FILE_NAME,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                purchases,
                file,
                ensure_ascii=False,
                indent=4
            )

        print("Данные сохранены.")

    except Exception as error:

        print("Ошибка сохранения:", error)


# =====================================
# ЗАГРУЗКА ДАННЫХ
# =====================================
def load_data():

    global purchases

    if os.path.exists(FILE_NAME):

        try:

            with open(
                FILE_NAME,
                "r",
                encoding="utf-8"
            ) as file:

                purchases = json.load(file)

        except Exception:

            purchases = []

    else:

        purchases = []


# =====================================
# ГЛАВНОЕ МЕНЮ
# =====================================
def main():
    print("программа работает")

    load_data()

    while True:

        print("\n===== МЕНЮ =====")
        print("1. Добавить покупку")
        print("2. Показать покупки")
        print("3. Общая сумма расходов")
        print("4. Расходы по категориям")
        print("5. Расходы за период")
        print("6. Сохранить данные")
        print("0. Выход")

        choice = input("Выберите пункт меню: ")

        if choice == "1":
            add_purchase()

        elif choice == "2":
            view_purchases()

        elif choice == "3":
            total_spent()

        elif choice == "4":
            spent_by_category()

        elif choice == "5":
            spent_by_period()

        elif choice == "6":
            save_data()

        elif choice == "0":

            save_data()

            print("Программа завершена.")

            break

        else:

            print("Неверный пункт меню.")

if __name__ == "__main__":
    main()