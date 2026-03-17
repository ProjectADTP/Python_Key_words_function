def max_number(a, b):
    if a > b:
        return a
    elif b > a:
        return b
    else:
        return None

def empty_function():
    pass

def even_numbers(n):
    count = 0
    while count <= n:
        if count % 2 == 0:
            yield count
        count += 1

def test_max_number():
    assert max_number(0, 0) is None, "Ошибка: числа должны быть равны"
    assert max_number(0, 1) == 1,  "Ошибка: второе число должно быть больше"
    assert max_number(3, 2) == 3,  "Ошибка: первое число должно быть больше"
    print("\nВсе тесты успешно пройдены!")

for number in even_numbers(10):
    print(number,end="\t")

test_max_number()
