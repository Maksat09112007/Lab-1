"""Модели предметной области (вариант 18): Student и Group."""

MIN_SCORE, MAX_SCORE = 0, 100


def clean_text(value, field):
    """Проверяет, что строковое поле не пустое, и убирает лишние пробелы."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Поле «{field}» не может быть пустым")
    return " ".join(value.split())


def validate_score(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError("Оценка должна быть числом")
    if not MIN_SCORE <= value <= MAX_SCORE:
        raise ValueError(f"Оценка {value} вне диапазона {MIN_SCORE}–{MAX_SCORE}")
    return value


class Student:
    """Студент: уникальный ID, ФИО и список оценок."""

    def __init__(self, student_id, name, grades=None):
        self.student_id = clean_text(student_id, "ID").upper()
        self.name = clean_text(name, "ФИО")
        if any(ch.isdigit() for ch in self.name):
            raise ValueError("ФИО не должно содержать цифры")
        self.grades = []
        for score in grades or []:
            self.add_grade(score)

    def add_grade(self, score):
        self.grades.append(validate_score(score))

    def average(self):
        """Средний балл или None, если оценок нет."""
        if not self.grades:
            return None
        return round(sum(self.grades) / len(self.grades), 2)

    def to_dict(self):
        return {"id": self.student_id, "name": self.name, "grades": list(self.grades)}

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict):
            raise ValueError("Запись студента должна быть объектом")
        try:
            return cls(data["id"], data["name"], data.get("grades", []))
        except KeyError as error:
            raise ValueError(f"У студента нет поля {error.args[0]!r}") from None

    def __repr__(self):
        return f"Student({self.student_id!r}, {self.name!r})"


class Group:
    """Учебная группа: код и словарь студентов {ID: Student}."""

    def __init__(self, code, max_size=30):
        self.code = clean_text(code, "код группы").upper()
        if isinstance(max_size, bool) or not isinstance(max_size, int) or max_size < 1:
            raise ValueError("Вместимость группы — целое число больше нуля")
        self.max_size = max_size
        self.students = {}

    def add_student(self, student):
        if not isinstance(student, Student):
            raise TypeError("Можно добавить только объект Student")
        if student.student_id in self.students:
            raise ValueError(f"Студент {student.student_id} уже в группе {self.code}")
        if len(self.students) >= self.max_size:
            raise ValueError(f"Группа {self.code} заполнена ({self.max_size} чел.)")
        self.students[student.student_id] = student

    def remove_student(self, student_id):
        student_id = clean_text(student_id, "ID").upper()
        if student_id not in self.students:
            raise KeyError(f"В группе {self.code} нет студента {student_id}")
        return self.students.pop(student_id)

    def find_by_name(self, query):
        query = clean_text(query, "запрос").casefold()
        return sorted((s for s in self.students.values() if query in s.name.casefold()),
                      key=lambda s: s.name)

    def average(self):
        """Средний балл группы по всем оценкам или None."""
        scores = [g for s in self.students.values() for g in s.grades]
        return round(sum(scores) / len(scores), 2) if scores else None

    def best_student(self):
        graded = [s for s in self.students.values() if s.grades]
        return max(graded, key=lambda s: (s.average(), s.name)) if graded else None

    def to_dict(self):
        return {"code": self.code, "max_size": self.max_size,
                "students": [s.to_dict() for s in self.students.values()]}

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict) or "code" not in data:
            raise ValueError("Запись группы должна содержать поле 'code'")
        group = cls(data["code"], data.get("max_size", 30))
        students = data.get("students", [])
        if not isinstance(students, list):
            raise ValueError(f"Студенты группы {group.code} должны быть списком")
        for item in students:
            group.add_student(Student.from_dict(item))
        return group
