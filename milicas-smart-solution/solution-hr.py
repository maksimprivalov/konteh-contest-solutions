#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'minimizeMaxLoad' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts following parameters:
#  1. INTEGER n
#  2. INTEGER k
#  3. INTEGER_ARRAY weights
#

def minimizeMaxLoad(n, k, weights):
    def can_fit(limit):
        count, total = 1, 0
        for w in weights:
            if total + w > limit:
                count += 1
                total = w
            else:
                total += w
        return count <= k

    lo = max(weights)
    hi = sum(weights)
    ans = hi
    while lo <= hi:
        mid = (lo + hi) // 2
        if can_fit(mid):
            ans = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ans

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    weights = list(map(int, input().rstrip().split()))

    result = minimizeMaxLoad(n, k, weights)

    fptr.write(str(result) + '\n')

    fptr.close()
