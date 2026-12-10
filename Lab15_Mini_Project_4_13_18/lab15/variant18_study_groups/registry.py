"""Реестр учебных групп (вариант 18).

Модуль связывает модели Student и Group и отвечает за правила,
которые касаются нескольких групп сразу: уникальность ID студента
во всём реестре, перевод между группами, общий поиск и статистику.
"""
from models import Group, Student, clean_text, validate_score


class GroupRegistry:
    def __init__(self):
        self.groups = {}  # {код группы: Group}

    # --- группы -------------------------------------------------------
    def add_group(self, code, max_size=30):
        group = Group(code, max_size)
        if group.code in self.groups:
            raise ValueError(f"Группа {group.code} уже существует")
        self.groups[group.code] = group
        return group

    def get_group(self, code):
        code = clean_text(code, "код группы").upper()
        if code not in self.groups:
            raise KeyError(f"Группа {code} не найдена")
        return self.groups[code]

    def remove_group(self, code):
        group = self.get_group(code)
        if group.students:
            raise ValueError(f"Нельзя удалить группу {group.code}: в ней есть студенты")
        del self.groups[group.code]

    # --- студенты -----------------------------------------------------
    def locate(self, student_id):
        """Возвращает (группа, студент) по ID или None."""
        student_id = clean_text(student_id, "ID").upper()
        for group in self.groups.values():
            if student_id in group.students:
                return group, group.students[student_id]
        return None

    def add_student(self, group_code, student_id, name):
        group = self.get_group(group_code)
        student = Student(student_id, name)
        found = self.locate(student.student_id)
        if found:
            raise ValueError(f"ID {student.student_id} уже занят в группе {found[0].code}")
        group.add_student(student)
        return student

    def add_grade(self, student_id, score):
        found = self.locate(student_id)
        if not found:
            raise KeyError(f"Студент {clean_text(student_id, 'ID').upper()} не найден")
        found[1].add_grade(score)
        return found[1]

    def move_student(self, student_id, target_code):
        target = self.get_group(target_code)
        found = self.locate(student_id)
        if not found:
            raise KeyError(f"Студент {clean_text(student_id, 'ID').upper()} не найден")
        source, student = found
        if source is target:
            raise ValueError(f"Студент уже в группе {target.code}")
        target.add_student(student)          # сначала проверки целевой группы
        source.remove_student(student.student_id)  # затем удаление из исходной
        return student

    def find_students(self, query):
        """Поиск по части ФИО во всех группах: список (код группы, Student)."""
        result = [(g.code, s) for g in self.groups.values() for s in g.find_by_name(query)]
        return sorted(result, key=lambda pair: (pair[1].name, pair[0]))

    # --- статистика и согласованность --------------------------------
    def statistics(self):
        rows = []
        for code in sorted(self.groups):
            group = self.groups[code]
            best = group.best_student()
            rows.append({"group": code, "students": len(group.students),
                         "average": group.average(),
                         "best": f"{best.name} ({best.average()})" if best else None})
        all_scores = [g for grp in self.groups.values()
                      for s in grp.students.values() for g in s.grades]
        total = {"groups": len(self.groups),
                 "students": sum(len(g.students) for g in self.groups.values()),
                 "average": round(sum(all_scores) / len(all_scores), 2) if all_scores else None}
        return rows, total

    def check_consistency(self):
        """Список найденных нарушений; пустой список — данные согласованы."""
        problems, seen = [], {}
        for code, group in self.groups.items():
            if code != group.code:
                problems.append(f"Ключ {code} не совпадает с кодом группы {group.code}")
            if len(group.students) > group.max_size:
                problems.append(f"Группа {code} переполнена")
            for sid, student in group.students.items():
                if sid != student.student_id:
                    problems.append(f"Ключ {sid} не совпадает с ID {student.student_id}")
                if sid in seen:
                    problems.append(f"Студент {sid} числится в группах {seen[sid]} и {code}")
                seen[sid] = code
                for score in student.grades:
                    try:
                        validate_score(score)
                    except (ValueError, TypeError):
                        problems.append(f"У студента {sid} недопустимая оценка {score!r}")
        return problems

    # --- сериализация ----------------------------------------------------
    def to_dict(self):
        return {"groups": [self.groups[c].to_dict() for c in sorted(self.groups)]}

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict) or not isinstance(data.get("groups"), list):
            raise ValueError("Ожидается объект с полем 'groups' (список)")
        registry = cls()
        for item in data["groups"]:
            group = Group.from_dict(item)
            if group.code in registry.groups:
                raise ValueError(f"Группа {group.code} записана дважды")
            registry.groups[group.code] = group
        problems = registry.check_consistency()
        if problems:
            raise ValueError("Данные несогласованы: " + "; ".join(problems))
        return registry
