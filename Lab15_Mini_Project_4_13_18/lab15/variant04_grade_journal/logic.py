MIN_SCORE = 0
MAX_SCORE = 100


def validate_score(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError("Оценка должна быть числом")
    if not MIN_SCORE <= value <= MAX_SCORE:  
        raise ValueError(f"Оценка {value} вне диапазона {MIN_SCORE}–{MAX_SCORE}")
    return value


def parse_score(text):
    if text is None or str(text).strip() == "":
        raise ValueError("Оценка не введена")
    try:
        value = float(str(text).strip().replace(",", "."))
    except ValueError:
        raise ValueError(f"«{text}» не является числом") from None
    if value.is_integer():
        value = int(value)
    return validate_score(value)


def normalize_subject(subject):
    if not isinstance(subject, str) or not subject.strip():
        raise ValueError("Название предмета не может быть пустым")
    return " ".join(subject.split())


def add_score(journal, subject, score):
    subject = normalize_subject(subject)
    validate_score(score)
    journal.setdefault(subject, []).append(score)
    return journal[subject]


def average(scores):
    if not scores:
        raise ValueError("Нет оценок для расчёта среднего")
    for score in scores:
        validate_score(score)
    return round(sum(scores) / len(scores), 2)


def subject_average(journal, subject):
    subject = normalize_subject(subject)
    if subject not in journal:
        raise KeyError(f"Предмет «{subject}» не найден")
    return average(journal[subject])


def overall_average(journal):
    """Средний балл по всем оценкам журнала."""
    all_scores = [score for scores in journal.values() for score in scores]
    return average(all_scores)


def report(journal):
    return [(subject, len(scores), average(scores))
            for subject, scores in sorted(journal.items()) if scores]
