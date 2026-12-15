#!/usr/bin/env python3
# NOTE: it is recommended to use this even if you don't understand the following code.

import sys, math, os
'''
# uncomment the two following lines if you want to read/write from files
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.stdin = open(current_dir + '\\input2.txt')
sys.stdout = open(current_dir + '\\output2.txt', 'w')
'''

def check(n, m, h, w):
    moves = [
                (h, w),
                (-h, w),
                (h, -w),
                (-h, -w),
                (w, h),
                (-w, h),
                (w, -h),
                (-w, -h),
    ]
    
    grid = [
        [0 for _ in range(m)]
        for _ in range(n)
    ]

    grid[0][0] = 1
    available_cells = 1

    to_check = [(0,0)]
    while available_cells < n*m or len(to_check) == 0:
        row, col = to_check[0]

        for move in moves:
            r = row + move[0]
            c = col + move[1]
            if (
                (0 <= r < n) and 
                (0 <= c < m) and 
                grid[r][c] == 0
            ):
                grid[r][c] = 1
                available_cells += 1
                to_check.append((r, c))

        to_check = to_check[1:]

    return 'NO' if available_cells < n*m else 'YES'
            

T = int(input().strip())
for test in range(1, T+1):
    N, M, H, W = map(int, input().strip().split())

    if math.gcd(H, W) != 1:
        print('NO')
    elif (H + W > N) or (H + W > M):
        print('NO')
    else:
        print(check(N, M, H, W))

sys.stdout.close()
