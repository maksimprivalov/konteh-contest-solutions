import os
import random

input_folder = os.path.join("data", "input")
output_folder = os.path.join("data", "output")
os.makedirs(input_folder, exist_ok=True)
os.makedirs(output_folder, exist_ok=True)


def can_fit(weights, limit, k):
    count, total = 1, 0
    for w in weights:
        if total + w > limit:
            count += 1
            total = w
        else:
            total += w
    return count <= k


def solve(n, k, weights):
    lo = max(weights)
    hi = sum(weights)
    ans = hi
    while lo <= hi:
        mid = (lo + hi) // 2
        if can_fit(weights, mid, k):
            ans = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ans


tests = []

# --- Ручные тесты ---
tests.append((5, 2,  [7, 2, 5, 10, 8]))               # Sample 0 → 18
tests.append((5, 2,  [1, 2, 3, 4, 5]))                 # Sample 1 → 9
tests.append((1, 1,  [5]))                              # один элемент, одна команда → 5
tests.append((3, 3,  [1, 2, 3]))                        # k==n, каждый элемент отдельно → 3
tests.append((5, 5,  [1, 2, 3, 4, 5]))                 # k==n → 5
tests.append((5, 1,  [1, 2, 3, 4, 5]))                 # k==1, вся сумма → 15
tests.append((4, 2,  [10, 10, 10, 10]))                 # симметричный → 20
tests.append((3, 2,  [0, 0, 0]))                        # все нули → 0
tests.append((4, 2,  [1000000, 1000000, 1000000, 1000000]))  # макс. веса → 2000000
tests.append((5, 3,  [1, 2, 3, 4, 5]))                 # → 6
tests.append((6, 3,  [10, 5, 5, 10, 5, 5]))            # симметричный с k=3 → 20
tests.append((4, 1,  [0, 0, 0, 1000000]))               # один тяжёлый в конце, k=1 → 1000000
tests.append((5, 2,  [1000000, 0, 0, 0, 1000000]))     # тяжёлые по краям → 1000000
tests.append((3, 2,  [5, 5, 5]))                        # → 10

# стресс-тест: n=1000, k=50, все максимальные веса
tests.append((1000, 50, [1000000] * 1000))              # → 20000000

# --- Случайные тесты ---
while len(tests) < 20:
    n = random.randint(1, 1000)
    k = random.randint(1, min(50, n))
    weights = [random.randint(0, 1000000) for _ in range(n)]
    tests.append((n, k, weights))


for i, (n, k, weights) in enumerate(tests):
    result = solve(n, k, weights)

    input_file  = os.path.join(input_folder,  f"input{i:02d}.txt")
    output_file = os.path.join(output_folder, f"output{i:02d}.txt")

    with open(input_file, "w") as f:
        f.write(f"{n} {k}\n")
        f.write(" ".join(map(str, weights)))

    with open(output_file, "w") as f:
        f.write(str(result))


print("20 tests generated in /data folder")
