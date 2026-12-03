"""Лабораторная работа №14. Вариант 18: проверка скобок."""


# Контракт: вход - строка из круглых скобок "(" и ")".
# Выход - bool: True, если скобки расставлены правильно (каждая "(" закрыта,
# ни одна ")" не стоит раньше своей "("). Пустая строка - True.
# Не строка или посторонний символ -> ValueError.
# Творческое задание: параметр ignore_other=False; если True, посторонние
# символы игнорируются ("(a+b)" -> True).
def is_balanced(s, ignore_other=False):
    if not isinstance(s, str):
        raise ValueError("Нужна строка")
    if not ignore_other and any(ch not in "()" for ch in s):
        raise ValueError("Допустимы только круглые скобки")
    # Исходный дефект (для воспроизведения): считает только количество,
    # порядок скобок не учитывается
    # return s.count("(") == s.count(")")
    balance = 0
    for ch in s:
        if ch == "(":
            balance += 1
        elif ch == ")":
            balance -= 1
            if balance < 0:
                return False
    return balance == 0
