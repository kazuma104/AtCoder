import sys


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    S = data[1:]
    order = sorted(range(N), key=S.__getitem__)
    ans = [0] * N
    for i, j in zip(order, order[1:]):
        a, b = S[i], S[j]
        n = 0
        for x, y in zip(a, b):
            if x != y:
                break
            n += 1
        ans[i] = max(ans[i], n)
        ans[j] = max(ans[j], n)
    print("\n".join(map(str, ans)))


main()
