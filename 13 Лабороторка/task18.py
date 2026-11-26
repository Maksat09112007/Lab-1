# -*- coding: utf-8 -*-
"""
Лабораторная работа №13. Коллекции и работа со структурами данных.
Вариант 18: Управление заказами (dict + deque).
"""
from collections import deque


# =====================================================================
# ВАРИАНТ 18 (повышенный). Управление заказами — СЛОВАРЬ + ОЧЕРЕДЬ ID
# Дополнительно: статистика по статусам
# =====================================================================
def task18_create(orders, queue, order_id, customer, item):
    """Создаёт заказ (статус 'new') и ставит его ID в очередь."""
    if order_id in orders:
        return False
    orders[order_id] = {"customer": customer, "item": item, "status": "new"}
    queue.append(order_id)
    return True


def task18_process_next(orders, queue):
    """Обрабатывает первый заказ из очереди. Возвращает его ID или None."""
    while queue:
        order_id = queue.popleft()
        if order_id in orders and orders[order_id]["status"] == "new":
            orders[order_id]["status"] = "done"
            return order_id
    return None


def task18_cancel(orders, queue, order_id):
    """Отменяет заказ в статусе 'new' и удаляет его ID из очереди."""
    order = orders.get(order_id)
    if order is None or order["status"] != "new":
        return False
    order["status"] = "cancelled"
    if order_id in queue:
        queue.remove(order_id)
    return True


def task18_check_consistency(orders, queue):
    """Проверка согласованности. Возвращает список найденных ошибок (пустой — всё верно)."""
    errors = []
    ids = list(queue)
    if len(ids) != len(set(ids)):
        errors.append("В очереди есть повторяющиеся ID")
    for oid in ids:
        if oid not in orders:
            errors.append(f"ID {oid} есть в очереди, но нет в словаре")
        elif orders[oid]["status"] != "new":
            errors.append(f"ID {oid} в очереди, но статус '{orders[oid]['status']}'")
    for oid, o in orders.items():
        if o["status"] == "new" and oid not in queue:
            errors.append(f"Заказ {oid} со статусом 'new' отсутствует в очереди")
    return errors


def task18_stats(orders):
    """Статистика: сколько заказов в каждом статусе."""
    stats = {"new": 0, "done": 0, "cancelled": 0}
    for o in orders.values():
        stats[o["status"]] += 1
    return stats


def task18_menu():
    orders, queue = {}, deque()
    while True:
        print("\n--- Управление заказами (dict + очередь ID) ---")
        print("1. Создать\n2. Обработать следующий\n3. Отменить")
        print("4. Проверить согласованность\n5. Статистика\n6. Показать все\n0. Назад")
        choice = input("Выбор: ").strip()
        if choice == "1":
            ok = task18_create(orders, queue, input("ID: ").strip(),
                               input("Клиент: "), input("Товар: "))
            print("Создан." if ok else "Такой ID уже есть.")
        elif choice == "2":
            r = task18_process_next(orders, queue)
            print(f"Обработан {r}" if r else "Очередь пуста.")
        elif choice == "3":
            ok = task18_cancel(orders, queue, input("ID: ").strip())
            print("Отменён." if ok else "Нельзя отменить (нет заказа или не 'new').")
        elif choice == "4":
            errs = task18_check_consistency(orders, queue)
            print("\n".join(errs) if errs else "Данные согласованы.")
        elif choice == "5":
            print(task18_stats(orders))
        elif choice == "6":
            for k, v in orders.items():
                print(k, v)
            print("Очередь:", list(queue))
        elif choice == "0":
            break


def task18_demo():
    print("\n=== ВАРИАНТ 18. Управление заказами (dict + deque) ===")
    orders, queue = {}, deque()
    task18_create(orders, queue, "A1", "Алия", "Ноутбук")
    task18_create(orders, queue, "A2", "Дамир", "Мышь")
    task18_create(orders, queue, "A3", "Айгерим", "Клавиатура")
    print("Дубликат A2 создан?", task18_create(orders, queue, "A2", "Ерлан", "Монитор"))
    print("Очередь:", list(queue))
    print("Обработан:", task18_process_next(orders, queue))
    print("Отмена A3:", task18_cancel(orders, queue, "A3"))
    print("Отмена A1 (уже выполнен):", task18_cancel(orders, queue, "A1"))
    print("Отмена X9 (нет такого):", task18_cancel(orders, queue, "X9"))
    print("Очередь:", list(queue))
    print("Согласованность:", task18_check_consistency(orders, queue) or "OK")
    queue.append("A1")  # намеренно портим данные
    print("После порчи данных:", task18_check_consistency(orders, queue))
    queue.pop()
    print("Статистика:", task18_stats(orders))
    print("Обработка пустой очереди:", task18_process_next(orders, deque()))


def main():
    while True:
        print("\n===== ЛР №13, вариант 18 =====")
        print("1. Меню (интерактивно)")
        print("2. Демонстрация")
        print("0. Выход")
        choice = input("Выбор: ").strip()
        if choice == "1":
            task18_menu()
        elif choice == "2":
            task18_demo()
        elif choice == "0":
            break


if __name__ == "__main__":
    main()
