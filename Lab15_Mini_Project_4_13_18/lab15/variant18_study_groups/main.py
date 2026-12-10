"""Консольный интерфейс системы управления учебными группами (вариант 18)."""
import os

import storage

DATA_FILE = "groups.json"
MENU = """
=== Учебные группы ===
1. Создать группу          5. Найти студента
2. Добавить студента       6. Список группы
3. Выставить оценку        7. Статистика
4. Перевести студента      8. Проверить согласованность
9. Сохранить               0. Сохранить и выйти"""


def fmt(value):
    return "—" if value is None else value


def run(path=DATA_FILE, read=input, write=print):
    try:
        reg = storage.load_registry(path)
        write(f"Загружено групп: {len(reg.groups)}")
    except ValueError as error:
        os.replace(path, path + ".bak")
        write(f"Не удалось загрузить данные: {error}")
        write(f"Файл сохранён как {path}.bak, начинаем с пустого реестра.")
        reg = storage.GroupRegistry()
    while True:
        write(MENU)
        choice = read("Выберите пункт: ").strip()
        try:
            if choice == "1":
                code = read("Код группы: ")
                size = read("Вместимость [30]: ").strip() or "30"
                if not size.isdigit():
                    raise ValueError("Вместимость должна быть целым числом")
                write(f"Группа {reg.add_group(code, int(size)).code} создана")
            elif choice == "2":
                student = reg.add_student(read("Код группы: "), read("ID студента: "),
                                          read("ФИО: "))
                write(f"Добавлен {student.name} ({student.student_id})")
            elif choice == "3":
                sid = read("ID студента: ")
                text = read("Оценка (0–100): ").strip().replace(",", ".")
                try:
                    score = float(text)
                except ValueError:
                    raise ValueError(f"«{text}» не является числом") from None
                student = reg.add_grade(sid, int(score) if score.is_integer() else score)
                write(f"{student.name}: средний балл {student.average()}")
            elif choice == "4":
                sid, target_code = read("ID студента: "), read("В группу: ")
                student = reg.move_student(sid, target_code)
                write(f"Студент {student.name} переведён в группу {target_code.strip().upper()}")
            elif choice == "5":
                found = reg.find_students(read("Часть ФИО: "))
                if not found:
                    write("Никого не найдено")
                for code, s in found:
                    write(f"  {s.student_id:<6} {s.name:<28} {code:<10} {fmt(s.average())}")
            elif choice == "6":
                group = reg.get_group(read("Код группы: "))
                write(f"Группа {group.code}: {len(group.students)}/{group.max_size}")
                for s in sorted(group.students.values(), key=lambda s: s.name):
                    write(f"  {s.student_id:<6} {s.name:<28} {fmt(s.average())}")
            elif choice == "7":
                rows, total = reg.statistics()
                for r in rows:
                    write(f"  {r['group']:<10} студентов: {r['students']:<3} "
                          f"средний: {fmt(r['average']):<6} лучший: {fmt(r['best'])}")
                write(f"Итого: групп {total['groups']}, студентов {total['students']}, "
                      f"средний балл {fmt(total['average'])}")
            elif choice == "8":
                problems = reg.check_consistency()
                write("Нарушений нет" if not problems else "\n".join(problems))
            elif choice in ("9", "0"):
                storage.save_registry(reg, path)
                write(f"Сохранено в {path}")
                if choice == "0":
                    break
            else:
                write("Нет такого пункта меню")
        except (ValueError, TypeError, KeyError, OSError) as error:
            message = error.args[0] if error.args else str(error)
            write(f"Ошибка: {message}")
    return reg


if __name__ == "__main__":
    run()
