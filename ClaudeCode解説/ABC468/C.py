from math import factorial


def number(P):  # 辞書順で、前にいくつあるか
    n = len(P)
    total = 0
    for i in range(n):
        smaller = sum(x < P[i] for x in P[i + 1:])
        total += smaller * factorial(n - 1 - i)
    return total


N = int(input())
P = list(map(int, input().split()))
Q = list(map(int, input().split()))
print(max(0, number(Q) - number(P) - 1))
