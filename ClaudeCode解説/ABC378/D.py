import sys


def main():
    H, W, K = map(int, input().split())
    w = W + 2
    S = "#" * w + "".join("#" + input() + "#" for _ in range(H)) + "#" * w
    free = [c == "." for c in S]
    steps = (1, -1, w, -w)

    def dfs(v, rest):
        if rest == 0:
            return 1
        free[v] = False
        total = 0
        for d in steps:
            if free[v + d]:
                total += dfs(v + d, rest - 1)
        free[v] = True
        return total

    print(sum(dfs(v, K) for v in range(len(S)) if free[v]))


main()
