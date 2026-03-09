import os
import random

input_folder = os.path.join("data", "input")
output_folder = os.path.join("data", "output")
os.makedirs(input_folder, exist_ok=True)
os.makedirs(output_folder, exist_ok=True)


def solve(n, target, delta):
    """Count subarrays with sum == target using prefix sum + hashmap."""
    prefix_count = {0: 1}
    prefix_sum = 0
    count = 0
    for value in delta:
        prefix_sum += value
        count += prefix_count.get(prefix_sum - target, 0)
        prefix_count[prefix_sum] = prefix_count.get(prefix_sum, 0) + 1
    return count


tests = []

# --- Ручные тесты ---
tests.append((3, 2,   [1, 1, 1]))                          # из условия → 2
tests.append((1, 5,   [5]))                                 # один элемент совпадает → 1
tests.append((1, 5,   [3]))                                 # один элемент не совпадает → 0
tests.append((5, 5,   [5, 5, 5, 5, 5]))                    # каждый элемент == target → 5
tests.append((4, 0,   [0, 0, 0, 0]))                       # все нули, target=0 → 10
tests.append((5, 0,   [1, -1, 1, -1, 1]))                  # чередование, target=0 → 6
tests.append((5, 15,  [1, 2, 3, 4, 5]))                    # только весь массив → 1
tests.append((3, -1,  [1, -1, -1]))                        # отрицательный target → 3
tests.append((5, -3,  [1, -2, 3, -4, 5]))                  # отрицательный target, микс → 1
tests.append((6, 7,   [3, 4, 7, 2, -1, 1]))                # несколько вариантов → ?
tests.append((5, 100, [1, 2, 3, 4, 5]))                    # target не достижим → 0
tests.append((5, 0,   [1, 2, 3, -3, -3]))                  # нули через суммы → ?
tests.append((6, 3,   [-1, 2, 3, -2, 5, -2]))              # смешанные знаки → ?
tests.append((-6, 0,  [6, -6, 6, -6, 6, -6]))              # target=0, чередование → ?

# исправляем последний тест (n должен быть положительным)
tests[-1] = (6, 0,  [6, -6, 6, -6, 6, -6])

# граничные значения элементов (target в рамках int: max ~2.1*10^9)
tests.append((2, 2000000000, [1000000000, 1000000000]))              # крупные числа → 1
tests.append((2, -2000000000, [-1000000000, -1000000000]))           # крупные отрицательные → 1

# большой ответ: 1000 единиц, target=1 → каждый одиночный элемент подходит → 1000
tests.append((1000, 1, [1] * 1000))

# стресс-тест для ломки O(n^2): n = 2*10^5
tests.append((200000, 1, [1] * 200000))  # ответ = 200000

INT_MAX = 2**31 - 1
INT_MIN = -(2**31)

# --- Случайные тесты ---
while len(tests) < 20:
    n = random.randint(1, 200000)
    delta = [random.randint(-10**9, 10**9) for _ in range(n)]
    # выбираем target как сумму короткого подотрезка — гарантируем попадание в int range
    l = random.randint(0, n - 1)
    r = random.randint(l, min(l + 1, n - 1))  # максимум 2 элемента → max sum 2*10^9 < 2^31-1
    target = sum(delta[l:r + 1])
    if INT_MIN <= target <= INT_MAX:
        tests.append((n, target, delta))


tests.append((5, 4,   [2, 2, 4, 0, 1]))                    # [2,2], [4], [4,0] → 3

for i, (n, target, delta) in enumerate(tests):
    result = solve(n, target, delta)

    input_file = os.path.join(input_folder, f"input{i:02d}.txt")
    output_file = os.path.join(output_folder, f"output{i:02d}.txt")

    with open(input_file, "w") as f:
        f.write(f"{n} {target}\n")
        f.write(" ".join(map(str, delta)))

    with open(output_file, "w") as f:
        f.write(str(result))


print("21 tests generated in /data folder")
