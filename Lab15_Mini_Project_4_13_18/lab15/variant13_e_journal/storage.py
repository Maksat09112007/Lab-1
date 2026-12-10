"""Сохранение и загрузка журнала в JSON (вариант 13)."""
import json
import os

from logic import normalize_name, validate_score


def save_journal(journal, path):
    """Сохраняет журнал во временный файл и затем заменяет основной,
    чтобы при сбое записи старые данные не потерялись."""
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as file:
        json.dump(journal, file, ensure_ascii=False, indent=2)
    os.replace(tmp_path, path)


def load_journal(path):
    """Загружает журнал. Если файла нет — возвращает пустой журнал.
    Повреждённый файл или неверная структура — ValueError."""
    if not os.path.exists(path):
        return {}
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(f"Файл {path} повреждён: {error.msg}") from None
    if not isinstance(data, dict):
        raise ValueError("В файле ожидается объект {ФИО: [оценки]}")
    journal = {}
    for name, scores in data.items():
        clean_name = normalize_name(name)
        if any(k.casefold() == clean_name.casefold() for k in journal):
            raise ValueError(f"Студент «{clean_name}» записан в файле дважды")
        if not isinstance(scores, list):
            raise ValueError(f"У студента «{clean_name}» оценки должны быть списком")
        journal[clean_name] = [validate_score(s) for s in scores]
    return journal
