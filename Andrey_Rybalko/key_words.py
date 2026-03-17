def max_number(a, b):
    if a != b:
        return a if a > b else b
    return None

def empty_function():
    pass

def even_numbers(n):
    for i in range(0, n + 1, 2):
        yield i

def test_max_number():
    assert max_number(0, 0) is None, "Ошибка: числа должны быть равны"
    assert max_number(0, 1) == 1,  "Ошибка: второе число должно быть больше"
    assert max_number(3, 2) == 3,  "Ошибка: первое число должно быть больше"
    print("\nВсе тесты успешно пройдены!")

for number in even_numbers(10):
    print(number,end="\t")

test_max_number()
