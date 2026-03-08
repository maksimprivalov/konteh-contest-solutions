import os
import random

input_folder = os.path.join("data", "input")
output_folder = os.path.join("data", "output")
os.makedirs(input_folder, exist_ok=True)
os.makedirs(output_folder, exist_ok=True)

def solve(n, m, a):
    l = r = 0
    res = 0
    for i in range(len(a)):
        while r < n and a[r] - a[l] <= m:
            r += 1
        res += n - r
        l += 1
    return res

def generate_sorted_array(n):
    arr = []
    cur = random.randint(1, 10)
    for _ in range(n):
        cur += random.randint(1, 20)
        arr.append(cur)
    return arr


tests = []


# Ручные тесты
tests.append((4, 4, [1, 3, 5, 8]))
tests.append((5, 3, [1, 2, 3, 7, 10]))
tests.append((2, 1, [1, 3]))
tests.append((5, 100, [1, 2, 3, 4, 5]))
tests.append((5, 1, [1, 10, 20, 30, 40]))
tests.append((6, 5, [1, 2, 3, 4, 5, 6]))
tests.append((5, 5, [1, 100000000, 200000000, 500000000, 1000000000]))
tests.append((6, 1000000000, [1, 2, 3, 4, 5, 6]))

# Случайные тесты с r пропорциональным реальному диапазону массива
while len(tests) < 20:
    n = random.randint(2, 100000)
    a = generate_sorted_array(n)
    total_range = a[-1] - a[0]
    frac = random.uniform(0.1, 0.9)
    m = max(1, int(total_range * frac))
    tests.append((n, m, a))


for i, (n, m, a) in enumerate(tests):
    result = solve(n, m, a)

    input_file = os.path.join(input_folder, f"input{i:02d}.txt")
    output_file = os.path.join(output_folder, f"output{i:02d}.txt")

    with open(input_file, "w") as f:
        f.write(f"{n} {m}\n")
        f.write(" ".join(map(str, a)))

    with open(output_file, "w") as f:
        f.write(str(result))


print("20 tests generated in /data folder")