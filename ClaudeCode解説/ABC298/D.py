import sys
from collections import deque


def main():
    MOD = 998244353
    data = sys.stdin.read().split("\n")
    Q = int(data[0])
    power = [1] * (Q + 2)
    for i in range(1, Q + 2):
        power[i] = power[i - 1] * 10 % MOD
    S = deque([1])
    value = 1
    out = []
    for q in range(1, Q + 1):
        t = data[q][0]
        if t == "1":
            x = int(data[q][2])
            S.append(x)
            value = (value * 10 + x) % MOD
        elif t == "2":
            d = S.popleft()
            value = (value - d * power[len(S)]) % MOD
        else:
            out.append(value)
    print("\n".join(map(str, out)))


main()
