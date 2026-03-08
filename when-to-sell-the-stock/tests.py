import os
import random

input_folder = os.path.join("data", "input")
output_folder = os.path.join("data", "output")
os.makedirs(input_folder, exist_ok=True)
os.makedirs(output_folder, exist_ok=True)


def solve(prices):
    n = len(prices)
    res = [0] * n
    stack = []  # (price, index)
    for i in range(n):
        while stack and prices[i] > stack[-1][0]:
            _, idx = stack.pop()
            res[idx] = i - idx
        stack.append((prices[i], i))
    return res


tests = []

tests.append([83, 84, 85, 81, 79, 82, 86, 53])
tests.append([1, 2, 3, 4, 5])
tests.append([7])
tests.append([5, 5, 5, 5])                        
tests.append([5, 4, 3, 2, 1])                  
tests.append([3, 5])                     
tests.append([5, 3])                            
tests.append([1, 1, 1, 1, 100])               
tests.append([1000000000, 0, 1000000000])        
tests.append([1, 3, 1, 3, 1, 3])              
tests.append([5, 5, 5, 3, 3, 3])              
tests.append([0, 1000000000, 0, 1000000000, 0]) 

while len(tests) < 20:
    n = random.randint(50000, 100000)
    prices = [random.randint(0, 1000000000) for _ in range(n)]
    tests.append(prices)


for i, prices in enumerate(tests):
    n = len(prices)
    result = solve(prices)

    input_file = os.path.join(input_folder, f"input{i:02d}.txt")
    output_file = os.path.join(output_folder, f"output{i:02d}.txt")

    with open(input_file, "w") as f:
        f.write(f"{n}\n")
        f.write(" ".join(map(str, prices)))

    with open(output_file, "w") as f:
        f.write(" ".join(map(str, result)))


print("20 tests generated in /data folder")
