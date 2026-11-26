# -*- coding: utf-8 -*-
"""
Лабораторная работа №13. Коллекции и работа со структурами данных.
Вариант 3: Каталог книг (list).
"""
import json


# =====================================================================
# ВАРИАНТ 3 (базовый). Каталог книг — СПИСОК (list)
# Дополнительно: сохранение каталога в JSON и загрузка из JSON
# =====================================================================
def task3_add_book(catalog, title):
    """Добавляет книгу. Возвращает True, если добавлена; False — если дубликат/пустое имя."""
    title = title.strip()
    if not title:
        return False
    for book in catalog:
        if book.casefold() == title.casefold():
            return False
    catalog.append(title)
    return True


def task3_find_books(catalog, substring):
    """Поиск по подстроке без учёта регистра. Пустая подстрока -> пустой результат."""
    substring = substring.strip().casefold()
    if not substring:
        return []
    return [book for book in catalog if substring in book.casefold()]


def task3_remove_book(catalog, title):
    """Удаляет книгу по названию (без учёта регистра). True — удалена, False — не найдена."""
    for i, book in enumerate(catalog):
        if book.casefold() == title.strip().casefold():
            catalog.pop(i)
            return True
    return False


def task3_save_json(catalog, filename):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)


def task3_load_json(filename):
    """Загружает каталог; если файла нет или он повреждён — возвращает пустой список."""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def task3_menu():
    catalog = task3_load_json("catalog.json")
    while True:
        print("\n--- Каталог книг ---")
        print("1. Добавить книгу\n2. Показать все\n3. Поиск по подстроке")
        print("4. Удалить книгу\n5. Сохранить в JSON\n0. Назад")
        choice = input("Выбор: ").strip()
        if choice == "1":
            ok = task3_add_book(catalog, input("Название: "))
            print("Добавлено." if ok else "Не добавлено (пусто или дубликат).")
        elif choice == "2":
            if not catalog:
                print("Каталог пуст.")
            for i, b in enumerate(catalog, 1):
                print(f"{i}. {b}")
        elif choice == "3":
            found = task3_find_books(catalog, input("Подстрока: "))
            print("\n".join(found) if found else "Ничего не найдено.")
        elif choice == "4":
            ok = task3_remove_book(catalog, input("Название: "))
            print("Удалено." if ok else "Такой книги нет.")
        elif choice == "5":
            task3_save_json(catalog, "catalog.json")
            print("Сохранено в catalog.json")
        elif choice == "0":
            break


def task3_demo():
    print("=== ВАРИАНТ 3. Каталог книг (list) ===")
    catalog = []
    for t in ["Абай жолы", "Война и мир", "Мастер и Маргарита", "Преступление и наказание"]:
        task3_add_book(catalog, t)
    print("Каталог:", catalog)
    print("Дубликат 'война и мир' добавлен?", task3_add_book(catalog, "война и мир"))
    print("Поиск 'ВОЙНА':", task3_find_books(catalog, "ВОЙНА"))
    print("Поиск 'и' :", task3_find_books(catalog, "и"))
    print("Удаление 'Абай жолы':", task3_remove_book(catalog, "Абай жолы"))
    print("Удаление несуществующей:", task3_remove_book(catalog, "Гарри Поттер"))
    task3_save_json(catalog, "catalog_demo.json")
    print("Загружено из JSON:", task3_load_json("catalog_demo.json"))


def main():
    while True:
        print("\n===== ЛР №13, вариант 3 =====")
        print("1. Меню (интерактивно)")
        print("2. Демонстрация")
        print("0. Выход")
        choice = input("Выбор: ").strip()
        if choice == "1":
            task3_menu()
        elif choice == "2":
            task3_demo()
        elif choice == "0":
            break


if __name__ == "__main__":
    main()
