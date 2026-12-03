 
def remove_duplicates(numbers, keep="first"):
    if not isinstance(numbers, list):
        raise ValueError("Нужен список чисел")
    for x in numbers:
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise ValueError("Элементы должны быть числами")
    if keep not in ("first", "last"):
        raise ValueError('keep должен быть "first" или "last"')
    # Исходный дефект (для воспроизведения): порядок теряется
    # return list(set(numbers))
    items = numbers if keep == "first" else numbers[::-1]
    seen = set()
    result = []
    for x in items:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result if keep == "first" else result[::-1]
