import sys


def main():
    data = sys.stdin.read().split()
    MOD = 998244353
    N, M = int(data[0]), int(data[1])
    S = data[2]
    parent = list(range(N))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for i in range(3, 3 + 2 * M, 2):
        a, b = find(int(data[i]) - 1), find(int(data[i + 1]) - 1)
        if a != b:
            parent[a] = b
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    size = {}
    letters = {}
    for v in range(N):
        r = find(v)
        size[r] = size.get(r, 0) + 1
        letters[r, S[v]] = letters.get((r, S[v]), 0) + 1
    ans = 1
    for c in size.values():
        ans = ans * fact[c] % MOD
    down = 1
    for c in letters.values():
        down = down * fact[c] % MOD
    ans = ans * pow(down, -1, MOD) % MOD
    if max(letters.values()) == 1:
        ans = ans * pow(2, -1, MOD) % MOD
    print(ans)


main()
