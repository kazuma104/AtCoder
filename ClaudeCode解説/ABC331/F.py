import sys
import random


def main():
    data = sys.stdin.buffer.read().split()
    N, Q = int(data[0]), int(data[1])
    S = [c - 96 for c in data[2]]
    tables = []
    for mod in (2147483647, 1000000007):
        base = random.randrange(1000, mod - 1000)
        power = [1] * (N + 1)
        for i in range(N):
            power[i + 1] = power[i] * base % mod
        F = [0] * (N + 1)
        G = [0] * (N + 1)
        for i in range(1, N + 1):
            F[i] = (F[i] + S[i - 1] * power[i - 1]) % mod
            G[i] = (G[i] + S[i - 1] * power[N - i]) % mod
            j = i + (i & -i)
            if j <= N:
                F[j] += F[i]
                G[j] += G[i]
        tables.append((mod, power, F, G))
    out = []
    pos = 3
    for _ in range(Q):
        l = int(data[pos + 1])
        if data[pos] == b"1":
            c = data[pos + 2][0] - 96
            change = c - S[l - 1]
            S[l - 1] = c
            for mod, power, F, G in tables:
                f = change * power[l - 1] % mod
                g = change * power[N - l] % mod
                i = l
                while i <= N:
                    F[i] = (F[i] + f) % mod
                    G[i] = (G[i] + g) % mod
                    i += i & -i
        else:
            r = int(data[pos + 2])
            ok = True
            for mod, power, F, G in tables:
                f = g = 0
                i = r
                while i:
                    f += F[i]
                    g += G[i]
                    i &= i - 1
                i = l - 1
                while i:
                    f -= F[i]
                    g -= G[i]
                    i &= i - 1
                if f % mod * power[N - r] % mod != g % mod * power[l - 1] % mod:
                    ok = False
                    break
            out.append("Yes" if ok else "No")
        pos += 3
    print("\n".join(out))


main()
