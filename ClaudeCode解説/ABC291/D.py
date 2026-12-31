import sys
input = sys.stdin.readline

N = int(input())
MOD = 998244353
a, b = map(int, input().split())
front = back = 1
for _ in range(N - 1):
    c, d = map(int, input().split())
    new_front = (front if a != c else 0) + (back if b != c else 0)
    new_back = (front if a != d else 0) + (back if b != d else 0)
    front, back = new_front % MOD, new_back % MOD
    a, b = c, d
print((front + back) % MOD)
