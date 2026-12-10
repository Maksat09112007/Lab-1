"""Логика электронного журнала (вариант 13).

Данные: словарь {ФИО студента: [оценки 0–100]}.
Словарь даёт поиск студента по ФИО за O(1) и исключает дубликаты,
список хранит оценки в порядке выставления.
"""

MIN_SCORE, MAX_SCORE = 0, 100


def normalize_name(name):
    """Проверяет ФИО и убирает лишние пробелы."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("ФИО не может быть пустым")
    name = " ".join(name.split())
    if any(ch.isdigit() for ch in name):
        raise ValueError("ФИО не должно содержать цифры")
    return name


def validate_score(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError("Оценка должна быть числом")
    if not MIN_SCORE <= value <= MAX_SCORE:
        raise ValueError(f"Оценка {value} вне диапазона {MIN_SCORE}–{MAX_SCORE}")
    return value


def parse_score(text):
    if text is None or not str(text).strip():
        raise ValueError("Оценка не введена")
    try:
        value = float(str(text).strip().replace(",", "."))
    except ValueError:
        raise ValueError(f"«{text}» не является числом") from None
    return validate_score(int(value) if value.is_integer() else value)


def find_key(journal, name):
    """Возвращает ФИО в том виде, как оно записано в журнале
    (сравнение без учёта регистра), или None."""
    name = normalize_name(name).casefold()
    for key in journal:
        if key.casefold() == name:
            return key
    return None


def add_student(journal, name):
    name = normalize_name(name)
    existing = find_key(journal, name)
    if existing is not None:
        raise ValueError(f"Студент «{existing}» уже есть в журнале")
    journal[name] = []
    return name


def remove_student(journal, name):
    key = find_key(journal, name)
    if key is None:
        raise KeyError(f"Студент «{normalize_name(name)}» не найден")
    del journal[key]


def add_grade(journal, name, score):
    key = find_key(journal, name)
    if key is None:
        raise KeyError(f"Студент «{normalize_name(name)}» не найден")
    journal[key].append(validate_score(score))
    return journal[key]


def student_average(scores):
    """Средний балл студента; у студента без оценок — None."""
    if not scores:
        return None
    return round(sum(scores) / len(scores), 2)


def find_students(journal, query):
    """Поиск по части ФИО без учёта регистра; результат отсортирован по ФИО."""
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Пустой поисковый запрос")
    query = query.strip().lower()
    return sorted(name for name in journal if query in name.lower())


def sorted_students(journal, by="name"):
    """Список (ФИО, средний балл). by='name' — по алфавиту,
    by='average' — по убыванию среднего (студенты без оценок в конце)."""
    rows = [(name, student_average(scores)) for name, scores in journal.items()]
    if by == "name":
        return sorted(rows, key=lambda row: row[0])
    if by == "average":
        return sorted(rows, key=lambda row: (row[1] is None, -(row[1] or 0), row[0]))
    raise ValueError("Сортировка возможна только по 'name' или 'average'")


def group_average(journal):
    """Средний балл группы по всем выставленным оценкам."""
    all_scores = [s for scores in journal.values() for s in scores]
    if not all_scores:
        raise ValueError("В журнале нет оценок")
    return round(sum(all_scores) / len(all_scores), 2)
