
def average(numbers, ndigits=None):
    if not isinstance(numbers, (list, tuple)) or len(numbers) == 0:
        raise ValueError("Нужен непустой список чисел")
    for x in numbers:
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise ValueError("Элементы должны быть числами")
    if ndigits is not None and (isinstance(ndigits, bool) or not isinstance(ndigits, int)):
        raise ValueError("ndigits должно быть целым числом")
    # result = sum(numbers) / (len(numbers) - 1)
    result = sum(numbers) / len(numbers)
    if ndigits is not None:
        result = round(result, ndigits)
    return result
