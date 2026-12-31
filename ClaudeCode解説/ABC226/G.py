import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    # (荷物の重さ, 人の体力) を、この順に試す
    order = [(5, 5), (4, 4), (4, 5), (3, 3), (3, 5), (3, 4),
             (2, 5), (2, 4), (2, 3), (2, 2),
             (1, 5), (1, 4), (1, 3), (1, 2), (1, 1)]
    out = []
    for i in range(1, len(data), 10):
        A = [0] + data[i:i + 5]
        B = [0] + data[i + 5:i + 10]
        for w, p in order:
            n = min(A[w], B[p])
            A[w] -= n
            B[p] -= n
            B[p - w] += n  # 残りの体力の人になる
        out.append("No" if any(A) else "Yes")
    print("\n".join(out))


main()
