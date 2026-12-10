"""Консольный интерфейс журнала оценок (вариант 4)."""
import logic

MENU = """
=== Журнал оценок ===
1. Добавить оценку
2. Средний балл по предмету
3. Общий средний балл
4. Отчёт по предметам
0. Выход"""


def run(read=input, write=print):
    journal = {}
    while True:
        write(MENU)
        choice = read("Выберите пункт: ").strip()
        try:
            if choice == "1":
                subject = read("Предмет: ")
                score = logic.parse_score(read("Оценка (0–100): "))
                scores = logic.add_score(journal, subject, score)
                write(f"Добавлено. Оценок по предмету: {len(scores)}")
            elif choice == "2":
                subject = read("Предмет: ")
                write(f"Средний балл: {logic.subject_average(journal, subject)}")
            elif choice == "3":
                write(f"Общий средний балл: {logic.overall_average(journal)}")
            elif choice == "4":
                rows = logic.report(journal)
                if not rows:
                    write("Журнал пуст")
                for subject, count, avg in rows:
                    write(f"{subject:<20} оценок: {count:<3} средний: {avg}")
            elif choice == "0":
                write("До свидания!")
                break
            else:
                write("Нет такого пункта меню")
        except (ValueError, TypeError, KeyError) as error:
            message = error.args[0] if error.args else str(error)
            write(f"Ошибка: {message}")
    return journal


if __name__ == "__main__":
    run()
