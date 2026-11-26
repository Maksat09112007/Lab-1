# -*- coding: utf-8 -*-
"""
Лабораторная работа №13. Коллекции и работа со структурами данных.
Вариант 8: Система заказов (deque).
"""
from collections import deque


# =====================================================================
# ВАРИАНТ 8 (средний). Система заказов — ОЧЕРЕДЬ (collections.deque)
# Дополнительно: журнал операций
# =====================================================================
def task8_add_order(queue, log, number, client):
    """Ставит заказ в конец очереди. Номер должен быть уникальным и положительным."""
    if not isinstance(number, int) or number <= 0:
        log.append(f"ОТКАЗ: некорректный номер {number}")
        return False
    if any(o["number"] == number for o in queue):
        log.append(f"ОТКАЗ: дубликат заказа №{number}")
        return False
    queue.append({"number": number, "client": client})
    log.append(f"ДОБАВЛЕН заказ №{number} ({client})")
    return True


def task8_serve_first(queue, log):
    """Выдаёт первый заказ (FIFO). Для пустой очереди возвращает None."""
    if not queue:
        log.append("ОТКАЗ: очередь пуста")
        return None
    order = queue.popleft()
    log.append(f"ВЫДАН заказ №{order['number']} ({order['client']})")
    return order


def task8_find_order(queue, number):
    """Поиск по номеру. Возвращает (позиция в очереди с 1, заказ) или None."""
    for position, order in enumerate(queue, 1):
        if order["number"] == number:
            return position, order
    return None


def task8_report(queue):
    """Отчёт об оставшихся заказах."""
    if not queue:
        return "Оставшихся заказов нет."
    lines = [f"Осталось заказов: {len(queue)}"]
    for position, o in enumerate(queue, 1):
        lines.append(f"  {position}. №{o['number']} — {o['client']}")
    return "\n".join(lines)


def task8_menu():
    queue, log = deque(), []
    while True:
        print("\n--- Система заказов (очередь) ---")
        print("1. Добавить заказ\n2. Выдать первый\n3. Найти по номеру")
        print("4. Отчёт об оставшихся\n5. Журнал операций\n0. Назад")
        choice = input("Выбор: ").strip()
        if choice == "1":
            try:
                num = int(input("Номер: "))
            except ValueError:
                num = -1
            ok = task8_add_order(queue, log, num, input("Клиент: "))
            print("Добавлен." if ok else "Не добавлен (см. журнал).")
        elif choice == "2":
            o = task8_serve_first(queue, log)
            print(f"Выдан заказ №{o['number']} ({o['client']})" if o else "Очередь пуста.")
        elif choice == "3":
            try:
                res = task8_find_order(queue, int(input("Номер: ")))
            except ValueError:
                res = None
            print(f"Позиция {res[0]}: {res[1]}" if res else "Заказ не найден.")
        elif choice == "4":
            print(task8_report(queue))
        elif choice == "5":
            print("\n".join(log) if log else "Журнал пуст.")
        elif choice == "0":
            break


def task8_demo():
    print("\n=== ВАРИАНТ 8. Система заказов (deque) ===")
    queue, log = deque(), []
    for num, client in [(101, "Алия"), (102, "Дамир"), (103, "Айгерим")]:
        task8_add_order(queue, log, num, client)
    print(task8_report(queue))
    print("Повторный заказ 102 принят?", task8_add_order(queue, log, 102, "Ерлан"))
    print("Поиск №103:", task8_find_order(queue, 103))
    print("Поиск №999:", task8_find_order(queue, 999))
    print("Выдан:", task8_serve_first(queue, log))
    print(task8_report(queue))
    task8_serve_first(queue, log)
    task8_serve_first(queue, log)
    print("Выдача из пустой очереди:", task8_serve_first(queue, log))
    print(task8_report(queue))
    print("Журнал операций:")
    for line in log:
        print("  ", line)


def main():
    while True:
        print("\n===== ЛР №13, вариант 8 =====")
        print("1. Меню (интерактивно)")
        print("2. Демонстрация")
        print("0. Выход")
        choice = input("Выбор: ").strip()
        if choice == "1":
            task8_menu()
        elif choice == "2":
            task8_demo()
        elif choice == "0":
            break


if __name__ == "__main__":
    main()
