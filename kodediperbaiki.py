THRESHOLD = 50

def calculate_total(numbers, multiplier):
    total = 0
    for number in numbers:
        if number > THRESHOLD:
            total += number * multiplier
        else:
            total += number
    return total

def print_result(result):
    print(f"Hasil: {result}")

data_numbers = [10, 60, 30, 80]
result = calculate_total(data_numbers, 2)
print_result(result)