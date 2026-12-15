#!/usr/bin/env python3
# NOTE: it is recommended to use this even if you don't understand the following code.

import sys

# uncomment the two following lines if you want to read/write from files
# sys.stdin = open('input.txt')
# sys.stdout = open('output.txt', 'w')

N, L, K = map(int, input().strip().split())

X = list(map(int, input().strip().split()))

p = 0


# INSERT YOUR CODE HERE
pe = []
pk = []

if N==0:
    pe.append(dict(d=L, s=0))

for i in range(N+1):
    if i == 0:
        d = X[i]
        s = 0
    elif i == N:
        d = L-(X[i-1]+K)
        s = X[i-1]+K
    else:
        d = X[i]-(X[i-1]+K)
        s = X[i-1]+K

    if d >= 2*K:
        pk.append(dict(d=d, s=s+K-1))
    elif d >= K:
        pe.append(dict(d=d, s=s))
    print(pe, pk)

if pk is not None:
    print(pk)
else:
    print(pe)


sys.stdout.close()
