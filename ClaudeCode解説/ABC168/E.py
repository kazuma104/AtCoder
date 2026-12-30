import sys
from math import gcd
from collections import Counter
input = sys.stdin.readline

N = int(input())
MOD = 10**9 + 7


def normalize(a, b):
    # a > 0、または a = 0 で b > 0 になるように符号をそろえる
    if a < 0 or (a == 0 and b < 0):
        return -a, -b
    return a, b


count = Counter()
zero = 0
for _ in range(N):
    a, b = map(int, input().split())
    if a == 0 and b == 0:
        zero += 1
    else:
        g = gcd(a, b)
        count[normalize(a // g, b // g)] += 1

ans = 1
done = set()
for (a, b), x in count.items():
    if (a, b) in done:
        continue
    other = normalize(-b, a)  # 垂直な向き
    y = count.get(other, 0)
    done.add(other)
    ans = ans * (pow(2, x, MOD) + pow(2, y, MOD) - 1) % MOD
print((ans - 1 + zero) % MOD)
