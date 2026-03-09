import os
import random
from math import gcd
from collections import defaultdict

input_folder = os.path.join("data", "input")
output_folder = os.path.join("data", "output")
os.makedirs(input_folder, exist_ok=True)
os.makedirs(output_folder, exist_ok=True)


def solve(n, K, nums):
    """O(n^2): fix middle index j, use prefix/suffix value counts."""
    count = 0
    suffix = defaultdict(int)
    for v in nums:
        suffix[v] += 1

    prefix = defaultdict(int)

    for j in range(n):
        suffix[nums[j]] -= 1
        if suffix[nums[j]] == 0:
            del suffix[nums[j]]

        for v, cnt in prefix.items():
            target = K - v - nums[j]
            if target <= 0:
                continue
            if target not in suffix:
                continue
            if gcd(gcd(v, nums[j]), target) != 1:
                continue
            count += cnt * suffix[target]

        prefix[nums[j]] += 1

    return count


tests = []

# --- Ручные тесты ---
tests.append((5, 10,  [2, 3, 5, 2, 6]))            # Sample 0 → 2
tests.append((3, 6,   [1, 2, 3]))                   # одна тройка, gcd=1 → 1
tests.append((3, 12,  [4, 6, 2]))                   # сумма=12, gcd(4,6,2)=2 → 0
tests.append((5, 3,   [1, 1, 1, 1, 1]))             # все единицы, gcd=1 → C(5,3)=10
tests.append((4, 6,   [2, 2, 2, 2]))                # все чётные, gcd=2 → 0
tests.append((5, 6,   [1, 2, 3, 4, 5]))             # (1,2,3) → 1
tests.append((4, 10,  [1, 2, 3, 4]))                # (1,2,3)=6✗ (1,3,4)? нет... (2,4,...) → 0? проверим
tests.append((6, 9,   [1, 2, 3, 4, 5, 6]))          # несколько троек
tests.append((3, 100, [1, 2, 3]))                   # K недостижим → 0
tests.append((4, 4,   [1, 1, 1, 2]))                # (1,1,2): gcd(1,1,2)=1 ✓ → C(3,2)=3 тройки
tests.append((5, 15,  [3, 5, 7, 1, 2]))             # (3,5,7)=15, gcd=1 → ?
tests.append((3, 3,   [1000000000, 1000000000, 1000000000]))  # макс. значения, K маленький → 0
tests.append((4, 3,   [1, 1, 1, 1]))                # (1,1,1): gcd=1, C(4,3)=4 → 4
tests.append((5, 10,  [5, 5, 5, 5, 5]))             # (5,5,5)? wait 5+5+5=15≠10 → 0, also gcd=5≠1

# стресс-тест: n=5000, все 1, K=3 → C(5000,3)
tests.append((5000, 3, [1] * 5000))

# --- Случайные тесты ---
while len(tests) < 20:
    n = random.randint(3, 500)
    K = random.randint(1, 1000)
    nums = [random.randint(1, 100) for _ in range(n)]
    tests.append((n, K, nums))


for i, (n, K, nums) in enumerate(tests):
    result = solve(n, K, nums)

    input_file  = os.path.join(input_folder,  f"input{i:02d}.txt")
    output_file = os.path.join(output_folder, f"output{i:02d}.txt")

    with open(input_file, "w") as f:
        f.write(f"{n} {K}\n")
        f.write(" ".join(map(str, nums)))

    with open(output_file, "w") as f:
        f.write(str(result))


print("20 tests generated in /data folder")
