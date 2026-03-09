#!/usr/bin/env python3
"""
Navigate Implicit Fibonacci Tree
---------------------------------
Given order k and two node labels a, b in a preorder-numbered
Fibonacci Tree FT(k), output the unique path from a to b.

Algorithm:
  1. Precompute subtree sizes: sz[1]=1, sz[2]=1, sz[i]=1+sz[i-1]+sz[i-2]
  2. For each target node, trace from root to that node by comparing
     the index against left/right subtree boundaries. Record the
     sequence of directions (L/R) — this is the "root-to-node" path.
  3. Find the LCA by stripping the longest common prefix of the two
     direction sequences.
  4. Reconstruct the actual preorder labels along the path:
     a upward to LCA, then LCA downward to b.

Time:  O(k) — each root-to-node path has length at most k.
Space: O(k) — only direction arrays and size table stored.
"""

import sys
from typing import List


def solve():
    input_data = sys.stdin.read().split()
    k = int(input_data[0])
    a = int(input_data[1])
    b = int(input_data[2])

    # Step 1: Build the subtree size table
    #   sz[i] = number of nodes in FT(i)
    max_order = max(k, 2) + 1
    sz = [0] * max_order
    sz[1] = 1
    if max_order > 2:
        sz[2] = 1
    for i in range(3, max_order):
        sz[i] = 1 + sz[i - 1] + sz[i - 2]

    # Step 2: Trace root-to-node path for a given preorder label.
    # Returns list of (preorder_label, direction_taken) tuples, plus
    # a list of just the labels visited (root first, target last).
    def root_to_node_path(order: int, target: int) -> List[int]:
        """
        Navigate from the root of FT(order) to the node with the
        given preorder label. Returns the sequence of preorder labels
        from root down to the target node, inclusive.
        """
        labels = []
        cur_order = order
        cur_root_label = 1  # root of current subtree in global numbering

        while True:
            labels.append(cur_root_label)

            if target == cur_root_label:
                # We've arrived
                break

            # Left subtree: FT(cur_order - 1), labels [cur_root_label+1 .. cur_root_label + sz[cur_order-1]]
            left_start = cur_root_label + 1
            left_size = sz[cur_order - 1]
            left_end = cur_root_label + left_size  # inclusive

            if left_start <= target <= left_end:
                # Target is in the left subtree
                cur_root_label = left_start  # root of left subtree
                cur_order = cur_order - 1
            else:
                # Target is in the right subtree
                right_start = left_end + 1   # root of right subtree
                cur_root_label = right_start
                cur_order = cur_order - 2

        return labels

    # Step 3: Get both paths from global root to a and to b
    path_a = root_to_node_path(k, a)
    path_b = root_to_node_path(k, b)

    # Step 4: Find LCA — longest common prefix
    lca_depth = 0
    min_len = min(len(path_a), len(path_b))
    for i in range(min_len):
        if path_a[i] == path_b[i]:
            lca_depth = i
        else:
            break
    else:
        # One path might be a prefix of the other
        lca_depth = min_len - 1

    # Step 5: Build the answer path
    # From a, go up to LCA (reverse of path_a[lca_depth:])
    # Then from LCA, go down to b (path_b[lca_depth:])
    up_segment = path_a[lca_depth:][::-1]   # a -> ... -> LCA (reversed)
    # Reverse to get: a at front, LCA at back
    # Actually up_segment starts from LCA and ends at a when reversed...
    # Let me think again:
    # path_a = [root, ..., LCA_node, ..., a]
    # path_a[lca_depth:] = [LCA_node, ..., a]
    # Reversed = [a, ..., LCA_node]
    # Then path_b[lca_depth+1:] = [nodes after LCA down to b]
    
    going_up = list(reversed(path_a[lca_depth:]))  # a ... LCA
    going_down = path_b[lca_depth + 1:]             # nodes after LCA toward b

    result = going_up + going_down

    print(" ".join(map(str, result)))


if __name__ == "__main__":
    solve()
