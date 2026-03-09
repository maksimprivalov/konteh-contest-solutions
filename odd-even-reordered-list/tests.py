import os
import random

input_folder = os.path.join("data", "input")
output_folder = os.path.join("data", "output")
os.makedirs(input_folder, exist_ok=True)
os.makedirs(output_folder, exist_ok=True)


def solve(values):
    """Odd positions first, then even positions (1-indexed)."""
    odds  = values[0::2]  # позиции 1, 3, 5, ...
    evens = values[1::2]  # позиции 2, 4, 6, ...
    return odds + evens


tests = []

# --- Ручные тесты ---
tests.append([1, 2, 3, 4, 5])                              # из условия → 1 3 5 2 4
tests.append([1])                                           # один узел → 1
tests.append([1, 2])                                        # два узла → 1 2
tests.append([1, 2, 3])                                     # нечётное кол-во → 1 3 2
tests.append([1, 2, 3, 4])                                  # чётное кол-во → 1 3 2 4
tests.append([5, 4, 3, 2, 1])                               # убывающий → 5 3 1 4 2
tests.append([-1, -2, -3, -4])                              # отрицательные → -1 -3 -2 -4
tests.append([5, 5, 5, 5, 5])                               # все одинаковые → 5 5 5 5 5
tests.append([1000000000, -1000000000, 1000000000])         # граничные значения
tests.append([0, 0, 0, 0, 0, 0])                            # все нули
tests.append([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])              # длинный чётный → 1 3 5 7 9 2 4 6 8 10
tests.append([42])                                          # один элемент
tests.append([-1000000000, 1000000000])                     # два элемента, граничные
tests.append([1, -1, 1, -1, 1, -1])                        # чередование знаков

# стресс-тест: n = 2*10^5
big = list(range(1, 200001))
tests.append(big)

# --- Случайные тесты ---
while len(tests) < 20:
    n = random.randint(1, 200000)
    values = [random.randint(-10**9, 10**9) for _ in range(n)]
    tests.append(values)


for i, values in enumerate(tests):
    n = len(values)
    result = solve(values)

    input_file = os.path.join(input_folder, f"input{i:02d}.txt")
    output_file = os.path.join(output_folder, f"output{i:02d}.txt")

    with open(input_file, "w") as f:
        f.write(f"{n}\n")
        f.write("\n".join(map(str, values)))

    with open(output_file, "w") as f:
        f.write(" ".join(map(str, result)))


print("20 tests generated in /data folder")
