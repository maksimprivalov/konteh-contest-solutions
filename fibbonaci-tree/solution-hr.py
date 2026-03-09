#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'findPath' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts following parameters:
#  1. INTEGER k
#  2. INTEGER a
#  3. INTEGER b
#

def findPath(k, a, b):
    max_order = max(k, 2) + 1
    sz = [0] * max_order
    sz[1] = 1
    sz[2] = 1
    for i in range(3, max_order):
        sz[i] = 1 + sz[i - 1] + sz[i - 2]

    def root_to_node(order, target):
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

    path_a = root_to_node(k, a)
    path_b = root_to_node(k, b)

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

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    k = int(input().strip())

    first_multiple_input = input().rstrip().split()

    a = int(first_multiple_input[0])

    b = int(first_multiple_input[1])

    result = findPath(k, a, b)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
