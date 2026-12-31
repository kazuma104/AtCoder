import sys


def period(s):  # 繰り返しのもとになる長さ
    n = len(s)
    fail = [0] * (n + 1)
    fail[0] = -1
    j = -1
    for i in range(n):
        while j >= 0 and s[i] != s[j]:
            j = fail[j]
        j += 1
        fail[i + 1] = j
    d = n - fail[n]
    return d if n % d == 0 else n


def main():
    S = sys.stdin.read().split()[1:]
    used = {}  # もとの文字列 → 使われた回数の集合
    start = {}  # (もとの文字列, p) → 次に調べる k
    ans = []
    for s in S:
        d = period(s)
        t = s[:d]
        p = len(s) // d
        done = used.setdefault(t, set())
        k = start.get((t, p), 1)
        while p * k in done:
            k += 1
        done.add(p * k)
        start[t, p] = k + 1
        ans.append(k)
    print(*ans)


main()
