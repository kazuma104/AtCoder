import sys
input = sys.stdin.readline


def main():
    N = int(input())
    boxes = [sorted(map(int, input().split())) for _ in range(N)]
    boxes.sort(key=lambda b: (b[0], -b[1]))
    number = {w: i for i, w in enumerate(sorted({b[1] for b in boxes}), 1)}
    size = len(number)
    INF = 10**10
    tree = [INF] * (size + 1)  # 最小値の BIT
    for h, w, d in boxes:
        i = number[w] - 1
        while i > 0:
            if tree[i] < d:
                print("Yes")
                return
            i &= i - 1
        i = number[w]
        while i <= size:
            if d < tree[i]:
                tree[i] = d
            i += i & -i
    print("No")


main()
