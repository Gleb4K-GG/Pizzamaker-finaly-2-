import hashlib
import json
import os

os.makedirs("json", exist_ok=True)
CONFIG_PATH = "json/config.json"
DATA_PATH = "json/data.json"

DEFAULT_DATA = {
    "tables": [True] * 26,
    "robot": {
        "available_toppings": [
            "пепперони", "грибы", "бекон", "оливки",
            "сыр чедр", "сыр блючиз", "солёные огурцы"
        ],
        "current_toppings": [],
        "inventory": {
            "тесто": 50,
            "соус": 50,
            "сыр": 40,
            "пепперони": 15,
            "грибы": 15,
            "бекон": 15,
            "оливки": 15,
            "сыр чедр": 15,
            "сыр блючиз": 15,
            "солёные огурцы": 15,
            "Картошка фри": 20,
            "Сырные палочки": 20,
            "Рисовые шарики с лососем во фритюре": 20,
            "Картошка по-деревенски": 20,
            "Мохито (безалкогольный)": 20,
            "Мохито": 20,
            "Кока-кола": 30,
            "Фанта": 30,
            "Спрайт": 30,
            "Обычная вода": 30,
            "Газированная вода": 30,
            "Капучино": 25,
            "Американо": 25,
            "Раф": 25,
            "Латте": 25
        }
    },
    "menu": {
        "Еда": {
            "Пицца 4 сыра": {
                "детская (маленькая)": "320 руб.",
                "взрослая (средняя)": "550 руб.",
                "взрослая (большая)": "720 руб.",
                "для маленькой компании (сет из 2-х пицц)": "990 руб.",
                "для большой компании (мега-размер 50 см)": "1350 руб."
            },
            "Пицца Пеперони": {
                "детская (маленькая)": "350 руб.",
                "взрослая (средняя)": "590 руб.",
                "взрослая (большая)": "790 руб.",
                "для маленькой компании (сет из 2-х пицц)": "1050 руб.",
                "для большой компании (мега-размер 50 см)": "1450 руб."
            },
            "Мясная пицца": {
                "детская (маленькая)": "380 руб.",
                "взрослая (средняя)": "640 руб.",
                "взрослая (большая)": "850 руб.",
                "для маленькой компании (сет из 2-х пицц)": "1150 руб.",
                "для большой компании (мега-размер 50 см)": "1550 руб."
            },
            "Пицца с беконом": {
                "детская (маленькая)": "360 руб.",
                "взрослая (средняя)": "610 руб.",
                "взрослая (большая)": "820 руб.",
                "для маленькой компании (сет из 2-х пицц)": "1100 руб.",
                "для большой компании (мега-размер 50 см)": "1500 руб."
            },
            "Пицца Римская": {
                "детская (маленькая)": "390 руб.",
                "взрослая (средняя)": "660 руб.",
                "взрослая (большая)": "890 руб.",
                "для маленькой компании (сет из 2-х пицц)": "1200 руб.",
                "для большой компании (мега-размер 50 см)": "1600 руб."
            },
            "Картошка фри": {
                "детская (маленькая)": "120 руб.",
                "взрослая (средняя)": "180 руб.",
                "взрослая (большая)": "240 руб.",
                "для маленькой компании (XL порция)": "310 руб.",
                "для большой компании (Party Box)": "480 руб."
            },
            "Сырные палочки": {
                "детская (маленькая)": "150 руб.",
                "взрослая (средняя)": "220 руб.",
                "взрослая (большая)": "290 руб.",
                "для маленькой компании (сет 12 шт.)": "420 руб.",
                "для большой компании (Party Box 24 шт.)": "750 руб."
            },
            "Рисовые шарики с лососем во фритюре": {
                "детская (маленькая)": "190 руб.",
                "взрослая (средняя)": "280 руб.",
                "взрослая (большая)": "380 руб.",
                "для маленькой компании (сет 10 шт.)": "520 руб.",
                "для большой компании (Party Box 20 шт.)": "950 руб."
            },
            "Картошка по-деревенски": {
                "детская (маленькая)": "130 руб.",
                "взрослая (средняя)": "190 руб.",
                "взрослая (большая)": "250 руб.",
                "для маленькой компании (XL порция)": "330 руб.",
                "для большой компании (Party Box)": "500 руб."
            }
        },
        "Сеты для компаний (Взрослые)": {
            "Сет 'Парочка Голубей' (на 2-4 чел.)": {
                "состав": "Пицца Римская (средняя), Картошка фри (XL порция), 2 Кока-колы",
                "цена": "1050 руб.",
                "расход": {"тесто": 1, "соус": 1, "сыр": 1, "Картошка фри": 1, "Кока-кола": 2}
            },
            "Сет 'Мясной Перекус' (на 2-4 чел.)": {
                "состав": "Мясная пицца (средняя), Рисовые шарики с лососем (сет 10 шт.)",
                "цена": "1020 руб.",
                "расход": {"тесто": 1, "соус": 1, "сыр": 1, "Рисовые шарики с лососем во фритюре": 1}
            },
            "Мега-Сет 'Стая Голубей' (на 6-10 чел.)": {
                "состав": "3 Большие пиццы (Пеперони, Мясная, С беконом), 2 Party Box (Фри и Деревенская), 2л Спрайта",
                "цена": "3800 руб.",
                "расход": {"тесто": 3, "соус": 3, "сыр": 3, "Картошка фри": 1, "Картошка по-деревенски": 1, "Спрайт": 2}
            },
            "Сет 'Римские Каникулы' (на 6-10 чел.)": {
                "состав": "2 Мега-пиццы 50см (Римская и 4 сыра), Party Box Сырных палочек (24 шт.), 4 Латте",
                "цена": "3900 руб.",
                "расход": {"тесто": 2, "соус": 2, "сыр": 2, "Сырные палочки": 1, "Латте": 4}
            }
        },
        "Напитки": {
            "Детские (Без кофеина)": [
                {"название": "Мохито (безалкогольный)", "цена": "180 руб."},
                {"название": "Кока-кола", "цена": "120 руб."},
                {"название": "Фанта", "цена": "120 руб."},
                {"название": "Спрайт", "цена": "120 руб."},
                {"название": "Обычная вода", "цена": "80 руб."},
                {"название": "Газированная вода", "цена": "90 руб."}
            ],
            "Взрослые (Содержат кофеин)": [
                {"название": "Капучино", "цена": "160 руб."},
                {"название": "Американо", "цена": "130 руб."},
                {"название": "Раф", "цена": "220 руб."},
                {"название": "Латте", "цена": "180 руб."}
            ],
            "Прохладительные напитки": [
                {"название": "Мохито", "цена": "180 руб."},
                {"название": "Кока-кола", "цена": "120 руб."},
                {"название": "Фанта", "цена": "120 руб."},
                {"название": "Спрайт", "цена": "120 руб."},
                {"название": "Обычная вода", "цена": "80 руб."},
                {"название": "Газированная вода", "цена": "90 руб."}
            ]
        }
    }
}

if not os.path.exists(CONFIG_PATH):
    password = "ZAQ!234567890plm"
    hashed_password = hashlib.sha256(password.encode("utf-8")).hexdigest()
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump({"admin_password": hashed_password}, f, indent=4)

if not os.path.exists(DATA_PATH):
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(DEFAULT_DATA, f, ensure_ascii=False, indent=4)


def load_data() -> dict:
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data: dict) -> None:
    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def extract_price(price_str: str) -> int:
    digits = "".join(ch for ch in price_str if ch.isdigit())
    return int(digits) if digits else 0


def book_table(number: int) -> bool:
    data = load_data()
    if 1 <= number <= 25:
        if data["tables"][number]:
            data["tables"][number] = False
            save_data(data)
            print(f"Столик №{number} успешно занят!")
            print("Ваш заказ принят. Ожидайте заказ в течение 15 минут.")
            return True
        else:
            print(f"[Ошибка] Столик №{number} уже занят! Выберите другой.")
            return False
    else:
        print("[Ошибка] Такого столика нет (доступны номера с 1 по 25).")
        return False


def handle_show_status() -> dict[int, str]:
    inventory = load_data()["robot"]["inventory"]
    print("\n--- Склад ингредиентов и продуктов ---")
    indexed_inv = {}
    for idx, (item_name, count) in enumerate(inventory.items(), start=1):
        print(f"  {idx}. {item_name}: {count} порц.")
        indexed_inv[idx] = item_name
    print("--------------------------------------\n")
    return indexed_inv


def handle_restock() -> None:
    data = load_data()
    inventory = data["robot"]["inventory"]
    indexed_inv = handle_show_status()

    print("Введите номера позиций через пробел (или 'все' для пополнения всего склада):")
    choice = input("Выбор: ").strip().lower()

    if choice == "все":
        try:
            amount = int(input("Сколько порций добавить к каждой позиции? "))
            if amount <= 0:
                print("[Ошибка] Количество должно быть больше 0.")
                return
            for key in inventory:
                inventory[key] += amount
            save_data(data)
            print(f"Все запасы успешно пополнены на +{amount} порц.!")
        except ValueError:
            print("[Ошибка] Введите корректное число.")
        return

    tokens = choice.split()
    invalid = [t for t in tokens if not (t.isdigit() and int(t) in indexed_inv)]
    if not tokens or invalid:
        print("[Ошибка] Указаны неверные номера позиций.")
        return

    try:
        amount = int(input("Сколько порций добавить к выбранным позициям? "))
        if amount <= 0:
            print("[Ошибка] Количество должно быть больше 0.")
            return
        for t in tokens:
            name = indexed_inv[int(t)]
            inventory[name] += amount
            print(f"• {name}: теперь {inventory[name]} порц.")
        save_data(data)
        print("Запасы успешно обновлены!")
    except ValueError:
        print("[Ошибка] Введите корректное число.")

def handle_free_tables() -> None:
    data = load_data()
    occupied = [str(i) for i, is_free in enumerate(data["tables"]) if i >= 1 and not is_free]
    if not occupied:
        print("Сейчас все столики свободны.")
        return

    print("Занятые столики:", ", ".join(occupied))
    cmd = input("Введите номер столика для освобождения (или 'все' для очистки всех): ").strip().lower()
    if cmd == "все":
        data["tables"] = [True] * 26
        save_data(data)
        print("Все столики успешно освобождены!")
    elif cmd.isdigit() and 1 <= int(cmd) <= 25:
        num = int(cmd)
        if not data["tables"][num]:
            data["tables"][num] = True
            save_data(data)
            print(f"Столик №{num} теперь свободен.")
        else:
            print(f"Столик №{num} и так был свободен.")
    else:
        print("[Ошибка] Неверный ввод.")

def run_admin_panel() -> None:
    print("\n=== Панель управления роботом и залом ===")
    while True:
        print(
            "\n1 — Показать статус запасов"
            "\n2 — Пополнить ингредиенты (выборочно или все)"
            "\n3 — Освободить столики"
            "\n0 — Выход"
        )
        choice = input("Выберите действие: ").strip()
        if choice == "1":
            handle_show_status()
        elif choice == "2":
            handle_restock()
        elif choice == "3":
            handle_free_tables()
        elif choice == "0":
            print("Выход из панели администратора.")
            break
        else:
            print("[Ошибка] Неизвестная команда.")

def print_menu(menu: dict, category: str) -> dict[int, dict]:
    idx = 1
    indexed_items = {}
    rules = {
        "с детьми": {
            "food_groups": ["детская", "взрослая"],
            "show_sets": False,
            "drink_groups": ["детские", "взрослые"],
        },
        "без детей": {
            "food_groups": ["взрослая"],
            "show_sets": False,
            "drink_groups": ["взрослая", "прохладительные"],
        },
        "с компанией": {
            "food_groups": ["взрослая", "компании"],
            "show_sets": True,
            "drink_groups": ["взрослая", "прохладительные"],
        },
    }
    cfg = rules.get(category, rules["с детьми"])

    print(f"\n{'=' * 42}\n ЕДА И СЕТЫ\n{'=' * 42}")
    food_groups_titles = {
        "детская": "▸ Детская еда",
        "взрослая": "▸ Взрослая еда",
        "компании": "▸ Еда для компаний",
    }

    for group_key in cfg["food_groups"]:
        print(f"\n{food_groups_titles[group_key]}")
        for dish, sizes in menu["Еда"].items():
            matched = {k: v for k, v in sizes.items() if group_key in k.lower()}
            if not matched:
                continue
            print(f"  {dish}:")
            is_pizza = "пицц" in dish.lower()
            for size, price in matched.items():
                print(f"    {idx}. {size} — {price}")
                if is_pizza:
                    pizzas_needed = 2 if "маленькой компании" in size.lower() else 1
                    ingredients = {"тесто": pizzas_needed, "соус": pizzas_needed, "сыр": pizzas_needed}
                else:
                    pizzas_needed = 0
                    ingredients = {dish: 1}

                indexed_items[idx] = {
                    "name": f"{dish} ({size})",
                    "price": extract_price(price),
                    "pizzas_count": pizzas_needed,
                    "ingredients": ingredients,
                }
                idx += 1

    if cfg["show_sets"] and "Сеты для компаний (Взрослые)" in menu:
        print("\n▸ Сеты для компаний")
        for set_name, info in menu["Сеты для компаний (Взрослые)"].items():
            print(f"  {idx}. {set_name} — {info['цена']}")
            print(f"      Состав: {info['состав']}")
            ingredients = info.get("расход", {})
            pizzas_in_set = ingredients.get("тесто", 0)
            indexed_items[idx] = {
                "name": set_name,
                "price": extract_price(info["цена"]),
                "pizzas_count": pizzas_in_set,
                "ingredients": ingredients,
            }
            idx += 1

    print(f"\n{'=' * 42}\n НАПИТКИ\n{'=' * 42}")
    for sub_name, drinks in menu["Напитки"].items():
        if not any(g in sub_name.lower() for g in cfg["drink_groups"]):
            continue
        print(f"\n▸ {sub_name}")
        for drink in drinks:
            print(f"  {idx}. {drink['название']} — {drink['цена']}")
            indexed_items[idx] = {
                "name": drink["название"],
                "price": extract_price(drink["цена"]),
                "pizzas_count": 0,
                "ingredients": {drink["название"]: 1},
            }
            idx += 1

    print()
    return indexed_items

def main() -> None:
    while True:
        role = input("\nВведите роль (гость / админ / (выход из программы)): ").strip().lower()
        if role in ("выход", "выход из программы"):
            print("Работа программы завершена.")
            break

        elif role == "гость":
            data = load_data()
            free_tables = [str(i) for i, is_free in enumerate(data["tables"]) if i >= 1 and is_free]
            if not free_tables:
                print("К сожалению, сейчас все 25 столиков заняты. Пожалуйста, подойдите позже.")
                continue

            while True:
                category = input("Выберите категорию (с детьми / без детей / с компанией): ").strip().lower()
                if category in ("с детьми", "без детей", "с компанией"):
                    break
                print("[Ошибка] Неверный выбор категории. Попробуйте ещё раз.")

            items = print_menu(data["menu"], category)
            inventory = data["robot"]["inventory"]

            while True:
                raw_order = input("Введите номера позиций через пробел: ").strip()
                tokens = raw_order.split()
                if not tokens:
                    print("[Ошибка] Вы ничего не ввели. Укажите номера блюд из меню.")
                    continue

                invalid = [t for t in tokens if not (t.isdigit() and int(t) in items)]
                if invalid:
                    print(f"[Ошибка] Позиций с номерами ({', '.join(invalid)}) нет в меню. Попробуйте ещё раз.")
                    continue

                chosen = [items[int(t)] for t in tokens]

                needed_ingredients: dict[str, int] = {}
                for item in chosen:
                    for ing_name, qty in item["ingredients"].items():
                        needed_ingredients[ing_name] = needed_ingredients.get(ing_name, 0) + qty

                missing = [
                    f"{name} (нужно {qty}, осталось {inventory.get(name, 0)})"
                    for name, qty in needed_ingredients.items()
                    if inventory.get(name, 0) < qty
                ]
                if missing:
                    print("[Ошибка] На складе не хватает продуктов для этого заказа:")
                    for m in missing:
                        print(f"  • {m}")
                    print("Выберите другие позиции или обратитесь к администратору для пополнения запасов.")
                    continue

                break

            total_price = sum(item["price"] for item in chosen)
            total_pizzas = sum(item["pizzas_count"] for item in chosen)
            robot = data["robot"]

            chosen_toppings = []
            if total_pizzas > 0:
                available_in_stock = [
                    t for t in robot["available_toppings"] if inventory.get(t, 0) > 0
                ]
                if available_in_stock:
                    print("\nДоступные топпинги (бесплатно к пицце):", ", ".join(available_in_stock))
                    while True:
                        raw_toppings = input("Введите топпинги через запятую (или Enter без топпингов): ").strip().lower()
                        if not raw_toppings:
                            chosen_toppings = []
                            break

                        requested = [x.strip() for x in raw_toppings.split(",") if x.strip()]
                        invalid_toppings = [t for t in requested if t not in available_in_stock]
                        if invalid_toppings:
                            print(f"[Ошибка] Недоступные топпинги: {', '.join(invalid_toppings)}. Попробуйте заново.")
                            continue

                        topping_counts = {t: requested.count(t) for t in set(requested)}
                        not_enough_toppings = [
                            t for t, cnt in topping_counts.items() if inventory.get(t, 0) < cnt
                        ]
                        if not_enough_toppings:
                            print(f"[Ошибка] Недостаточно на складе: {', '.join(not_enough_toppings)}.")
                            continue

                        chosen_toppings = requested
                        for t in chosen_toppings:
                            needed_ingredients[t] = needed_ingredients.get(t, 0) + 1
                            print(f"Добавлен топпинг: {t}")
                        break
                else:
                    print("\n[Инфо] Дополнительные топпинги временно закончились.")

            print("\n--- Ваш чек ---")
            for item in chosen:
                print(f"• {item['name']} — {item['price']} руб.")
            if chosen_toppings:
                print(f"• Топпинги к пицце: {', '.join(chosen_toppings)}")
            print(f"Итого к оплате: {total_price} руб.")

            while True:
                payment_method = input("Чем вы оплачиваете (картой или наличными): ").strip().lower()
                if payment_method == "наличными":
                    try:
                        cash = float(input("Введите сумму оплаты: "))
                        if cash >= total_price:
                            print(f"Оплата принята! Сдача: {cash - total_price:.2f} руб.")
                            break
                        else:
                            print(f"[Ошибка] Недостаточно средств (нужно {total_price} руб.). Попробуйте снова.")
                    except ValueError:
                        print("[Ошибка] Введите число. Попробуйте снова.")
                elif payment_method == "картой":
                    print("Оплата картой прошла успешно!")
                    break
                else:
                    print("[Ошибка] Неизвестный способ оплаты. Введите 'картой' или 'наличными'.")
            print("---------------\n")

            for ing_name, qty in needed_ingredients.items():
                if ing_name in data["robot"]["inventory"]:
                    data["robot"]["inventory"][ing_name] -= qty
            save_data(data)

            if total_pizzas > 0:
                print("Отправляем пиццу в печь...")
                toppings_str = ", ".join(chosen_toppings) if chosen_toppings else "без топпингов"
                print(f"Готово! Ваша пицца ({toppings_str}) испечена.\n")

            print("Свободные столики:", ", ".join(free_tables))
            while True:
                try:
                    table_num = int(input("Выберите номер столика (1-25): "))
                    if book_table(table_num):
                        break
                except ValueError:
                    print("Введите корректный номер столика (число от 1 до 25).")

        elif role == "админ":
            entered_pass = input("Введите пароль администратора: ")
            entered_hash = hashlib.sha256(entered_pass.encode("utf-8")).hexdigest()
            try:
                with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                    saved_data = json.load(f)
                if entered_hash == saved_data.get("admin_password"):
                    print("Доступ разрешён! Добро пожаловать в панель администратора.")
                    run_admin_panel()
                else:
                    print("Неверный пароль!")
            except FileNotFoundError:
                print(f"Файл конфигурации {CONFIG_PATH} не найден.")
            except json.JSONDecodeError:
                print("Ошибка чтения JSON в файле конфигурации.")

        else:
            print("Неизвестная роль. Введите 'гость', 'админ' или 'выход'.")


if __name__ == "__main__":
    main()
