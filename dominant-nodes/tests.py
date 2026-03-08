import os
import random
from collections import deque

input_folder = os.path.join("data", "input")
output_folder = os.path.join("data", "output")
os.makedirs(input_folder, exist_ok=True)
os.makedirs(output_folder, exist_ok=True)


def solve(entries):
    """Count dominant nodes. A node is dominant if no ancestor has a greater value."""
    if not entries or entries[0] == 'null':
        return 0
    count = 1  # root is always dominant
    root_val = int(entries[0])
    queue = deque([(root_val, root_val)])  # (val, max_so_far_on_path)
    idx = 1
    while queue and idx < len(entries):
        node_val, max_so_far = queue.popleft()
        for _ in range(2):  # left then right child
            if idx >= len(entries):
                break
            entry = entries[idx]
            idx += 1
            if entry != 'null':
                child_val = int(entry)
                if child_val >= max_so_far:
                    count += 1
                queue.append((child_val, max(max_so_far, child_val)))
    return count


def generate_level_order(num_nodes, min_val=-10000, max_val=10000):
    """Generate a complete binary tree in level-order format (with nulls)."""
    if num_nodes == 0:
        return []
    values = [random.randint(min_val, max_val) for _ in range(num_nodes)]
    result = []
    q = deque([0])
    while q:
        i = q.popleft()
        if i >= num_nodes:
            result.append('null')
        else:
            result.append(str(values[i]))
            l, r = 2 * i + 1, 2 * i + 2
            if l < num_nodes or r < num_nodes:
                q.append(l)
                q.append(r)
    return result


tests = []

# --- Ручные тесты (для людей) ---
#   5
#  / \
# 3   8       ответ: 3 (узлы 5, 8, 6 — доминируют)
#  \
#   6 (ребёнок 3)
# Примечание: формат [5,3,8,null,6] — у 3 нет левого ребёнка, только правый 6
tests.append(['5', '3', '8', 'null', '6'])

#   1
#  / \
# 5   2       ответ: 3 (все три узла доминируют: 1 корень, 5>=1, 2>=1)
tests.append(['1', '5', '2'])

# --- Граничные и важные случаи ---
tests.append(['42'])                                                           # один узел → 1
tests.append(['5', '5', '5', '5', '5'])                                       # все равны → все доминируют → 5
tests.append(['10', '3', '7', '1', '2', '5', '6'])                           # корень — максимум → только 1
tests.append(['-5', '-10', '-3'])                                              # отрицательные значения
tests.append(['-10000', '10000', '-10000'])                                    # граничные значения min/max
tests.append(['10', '5', 'null', '3', 'null', '1', 'null'])                  # убывающая левая ветка → 1
tests.append(['1', 'null', '2', 'null', '3', 'null', '4'])                   # возрастающая правая ветка → 4
tests.append(['1', '2', '3', '4', '5', '6', '7'])                            # возрастающее полное дерево → все 7
tests.append(['7', '6', '5', '4', '3', '2', '1'])                            # убывающее полное дерево → 1
tests.append(['5', '1', '5', 'null', 'null', '3', '8'])                      # дублирующееся значение корня

# --- Случайные тесты с большими числами ---
while len(tests) < 20:
    num_nodes = random.randint(10000, 50000)
    entries = generate_level_order(num_nodes)
    tests.append(entries)


for i, entries in enumerate(tests):
    n = len(entries)
    result = solve(entries)

    input_file = os.path.join(input_folder, f"input{i:02d}.txt")
    output_file = os.path.join(output_folder, f"output{i:02d}.txt")

    with open(input_file, "w") as f:
        f.write(f"{n}\n")
        f.write("\n".join(entries))

    with open(output_file, "w") as f:
        f.write(str(result))


print("20 tests generated in /data folder")
