import sys


def main():
    H, W, D = map(int, input().split())
    w = W + 2
    S = "#" * w + "".join("#" + input() + "#" for _ in range(H)) + "#" * w
    free = [c != "#" for c in S]
    now = [i for i, c in enumerate(S) if c == "H"]
    for i in now:
        free[i] = False
    ans = len(now)
    for _ in range(D):
        after = []
        for v in now:
            for u in (v - 1, v + 1, v - w, v + w):
                if free[u]:
                    free[u] = False
                    after.append(u)
        if not after:
            break
        ans += len(after)
        now = after
    print(ans)


main()
