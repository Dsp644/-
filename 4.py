# Ввод чисел через пробел
numbers = list(map(int, input().split()))

# Вывод всех элементов
print("Вектор:", numbers)

# Вывод элементов по одному
print("Элементы:")
for num in numbers:
    print(num)
