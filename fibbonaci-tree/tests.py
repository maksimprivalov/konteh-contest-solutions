import os
import random

input_folder = os.path.join("data", "input")
output_folder = os.path.join("data", "output")
os.makedirs(input_folder, exist_ok=True)
os.makedirs(output_folder, exist_ok=True)


def build_sz(k):
    sz = [0] * (max(k, 2) + 1)
    sz[1] = 1
    sz[2] = 1
    for i in range(3, len(sz)):
        sz[i] = 1 + sz[i - 1] + sz[i - 2]
    return sz


def root_to_node(order, target, sz):
    labels = []
    cur_order = order
    cur_root = 1
    while True:
        labels.append(cur_root)
        if target == cur_root:
            break
        left_start = cur_root + 1
        left_size  = sz[cur_order - 1]
        left_end   = cur_root + left_size
        if left_start <= target <= left_end:
            cur_root  = left_start
            cur_order = cur_order - 1
        else:
            cur_root  = left_end + 1
            cur_order = cur_order - 2
    return labels


def solve(k, a, b):
    sz = build_sz(k)
    path_a = root_to_node(k, a, sz)
    path_b = root_to_node(k, b, sz)

    lca_depth = 0
    for i in range(min(len(path_a), len(path_b))):
        if path_a[i] == path_b[i]:
            lca_depth = i
        else:
            break
    else:
        lca_depth = min(len(path_a), len(path_b)) - 1

    going_up   = list(reversed(path_a[lca_depth:]))
    going_down = path_b[lca_depth + 1:]
    return going_up + going_down


tests = []

# --- Ручные тесты ---
tests.append((5, 3,  7))   # Sample 0 → 3 2 1 7
tests.append((4, 4,  5))   # Sample 1 → 4 2 1 5
tests.append((5, 1,  9))   # Sample 2 → 1 7 9
tests.append((1, 1,  1))   # k=1, a==b, единственный узел → 1
tests.append((2, 1,  1))   # k=2, a==b → 1
tests.append((3, 1,  3))   # k=3: 1→3 (вниз направо) → 1 3
tests.append((5, 4,  5))   # братья: LCA=3 → 4 3 5
tests.append((5, 5,  9))   # LCA=корень, длинный путь → 5 3 2 1 7 9
tests.append((5, 7,  7))   # a==b, не корень → 7
tests.append((5, 1,  1))   # a==b==корень → 1
tests.append((5, 4,  9))   # a в левом поддереве, b в правом → через корень
tests.append((6, 1,  15))  # k=6 (15 узлов), корень → самый правый
tests.append((6, 8,  11))  # k=6, два узла в левом поддереве
tests.append((3, 2,  3))   # братья в маленьком дереве → 2 1 3

# k=60: путь от корня до самого правого узла (стресс на большие числа)
sz60 = build_sz(60)
tests.append((60, 1, sz60[60]))

# --- Случайные тесты ---
while len(tests) < 20:
    k = random.randint(1, 60)
    sz = build_sz(k)
    n = sz[k]
    a = random.randint(1, n)
    b = random.randint(1, n)
    tests.append((k, a, b))


for i, (k, a, b) in enumerate(tests):
    result = solve(k, a, b)

    input_file  = os.path.join(input_folder,  f"input{i:02d}.txt")
    output_file = os.path.join(output_folder, f"output{i:02d}.txt")

    with open(input_file, "w") as f:
        f.write(f"{k}\n")
        f.write(f"{a} {b}")

    with open(output_file, "w") as f:
        f.write(" ".join(map(str, result)))


print("20 tests generated in /data folder")
