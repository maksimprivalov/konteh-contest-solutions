#!/bin/python3

import math
import os
import random
import re
import sys
from math import gcd
from collections import defaultdict

#
# Complete the 'countGoodTriplets' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts following parameters:
#  1. INTEGER n
#  2. INTEGER K
#  3. INTEGER_ARRAY nums
#

def countGoodTriplets(n, K, nums):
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

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    K = int(first_multiple_input[1])

    nums = list(map(int, input().rstrip().split()))

    result = countGoodTriplets(n, K, nums)

    fptr.write(str(result) + '\n')

    fptr.close()
