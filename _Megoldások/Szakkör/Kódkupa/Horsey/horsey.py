#!/usr/bin/env python3
# NOTE: it is recommended to use this even if you don't understand the following code.

import sys, math, os
'''
# uncomment the two following lines if you want to read/write from files
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.stdin = open(current_dir + '\\input2.txt')
sys.stdout = open(current_dir + '\\output2.txt', 'w')
'''

T = int(input().strip())
for test in range(1, T+1):
    N, M, H, W = map(int, input().strip().split())

    if H*W == 1:                # ha 1-1 a lépés, akkor ok
        print('YES')
    elif math.gcd(H, W) != 1:   # relatív prímnek kell lenniük
        print('NO')
    elif H + W > min(N, M):     # legyen hely kettőt lépni
        print('NO')
    elif H%2 == W%2:            # ellentétes paritás kell, hogy fehérről feketére tudjon ugrani
        print('NO')
    elif (min(H, W) >= min(N, M)) or (max(H, W) >= max(N, M)):    # egy lépés férjen el
        print('NO')
    else:
        print('YES')

sys.stdout.close()
