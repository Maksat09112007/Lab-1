"""Сохранение и загрузка реестра групп в JSON (вариант 18)."""
import json
import os

from registry import GroupRegistry


def save_registry(registry, path):
    problems = registry.check_consistency()
    if problems:
        raise ValueError("Сохранение отменено: " + "; ".join(problems))
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as file:
        json.dump(registry.to_dict(), file, ensure_ascii=False, indent=2)
    os.replace(tmp_path, path)  # атомарная замена: старый файл не портится при сбое


def load_registry(path):
    """Отсутствующий файл — пустой реестр; повреждённый — ValueError."""
    if not os.path.exists(path):
        return GroupRegistry()
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(f"Файл {path} повреждён: {error.msg}") from None
    try:
        return GroupRegistry.from_dict(data)
    except TypeError as error:
        raise ValueError(f"Неверные данные в файле: {error}") from None
