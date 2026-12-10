"""Консольный интерфейс электронного журнала (вариант 13)."""
import os

import logic
import storage

DATA_FILE = "journal.json"
MENU = """
=== Электронный журнал ===
1. Добавить студента       5. Список по алфавиту
2. Выставить оценку        6. Рейтинг по среднему баллу
3. Удалить студента        7. Средний балл группы
4. Найти студента          8. Сохранить
0. Сохранить и выйти"""


def print_rows(rows, write):
    if not rows:
        write("Журнал пуст")
    for name, avg in rows:
        write(f"  {name:<30} {avg if avg is not None else 'нет оценок'}")


def run(path=DATA_FILE, read=input, write=print):
    try:
        journal = storage.load_journal(path)
        write(f"Загружено студентов: {len(journal)}")
    except (ValueError, TypeError) as error:
        backup = path + ".bak"
        os.replace(path, backup)  # не затираем повреждённый файл при сохранении
        write(f"Не удалось загрузить данные: {error}")
        write(f"Файл сохранён как {backup}, начинаем с пустого журнала.")
        journal = {}
    while True:
        write(MENU)
        choice = read("Выберите пункт: ").strip()
        try:
            if choice == "1":
                name = logic.add_student(journal, read("ФИО: "))
                write(f"Студент «{name}» добавлен")
            elif choice == "2":
                name = read("ФИО: ")
                score = logic.parse_score(read("Оценка (0–100): "))
                scores = logic.add_grade(journal, name, score)
                write(f"Оценка выставлена. Средний балл: {logic.student_average(scores)}")
            elif choice == "3":
                logic.remove_student(journal, read("ФИО: "))
                write("Студент удалён")
            elif choice == "4":
                found = logic.find_students(journal, read("Часть ФИО: "))
                write("Найдено: " + (", ".join(found) if found else "никого"))
            elif choice == "5":
                print_rows(logic.sorted_students(journal, "name"), write)
            elif choice == "6":
                print_rows(logic.sorted_students(journal, "average"), write)
            elif choice == "7":
                write(f"Средний балл группы: {logic.group_average(journal)}")
            elif choice in ("8", "0"):
                storage.save_journal(journal, path)
                write(f"Сохранено в {path}")
                if choice == "0":
                    break
            else:
                write("Нет такого пункта меню")
        except (ValueError, TypeError, KeyError, OSError) as error:
            message = error.args[0] if error.args else str(error)
            write(f"Ошибка: {message}")
    return journal


if __name__ == "__main__":
    run()
