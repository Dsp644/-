def find_max(arr):
    if not arr:
        return None
    max_element = arr[0]
    for num in arr:
        if num > max_element:
            max_element = num
    return max_element

# Ввод массива с клавиатуры
numbers = list(map(int, input().split()))
result = find_max(numbers)
print(result)
