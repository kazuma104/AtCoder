from math import gcd

N = int(input())
A = list(map(int, input().split()))
SIZE = max(A) + 1
count = [0] * SIZE
for a in A:
    count[a] += 1

pairwise = all(sum(count[d::d]) <= 1 for d in range(2, SIZE))

g = 0
for a in A:
    g = gcd(g, a)

if pairwise:
    print("pairwise coprime")
elif g == 1:
    print("setwise coprime")
else:
    print("not coprime")
