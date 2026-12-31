import sys
from functools import cmp_to_key


def compare(a, b):
    x, y = a + b, b + a
    return -1 if x < y else 1 if x > y else 0


def main():
    data = sys.stdin.read().split()
    by_rule = cmp_to_key(compare)
    p = 1
    for _ in range(int(data[0])):
        N = int(data[p])
        S = data[p + 1:p + 1 + N]
        p += 1 + N
        items = sorted([((s * (64 // len(s) + 1))[:64], s) for s in S])
        S = []
        i = 0
        while i < N:
            j = i + 1
            long = len(items[i][1]) > 32
            while j < N and items[j][0] == items[i][0]:
                long = long or len(items[j][1]) > 32
                j += 1
            group = [s for _, s in items[i:j]]
            if j - i > 1 and long:
                group.sort(key=by_rule)
            S += group
            i = j
        same = False
        for a, b in zip(S, S[1:]):
            if a[0] == b[0] and a + b == b + a:
                same = True
                break
        if same:
            print("".join(S))
            continue
        head = "".join(S[:-3])
        tail = S[-3:]
        best = "".join(tail[:-2] + [tail[-1], tail[-2]])
        if N >= 3:
            best = min(best, tail[1] + tail[0] + tail[2])
        print(head + best)


main()
