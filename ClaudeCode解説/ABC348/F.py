import sys


def main():
    input = sys.stdin.readline
    N, M = map(int, input().split())
    A = [list(map(int, input().split())) for _ in range(N)]
    row = [0] * N
    bits = [1 << i for i in range(N)]
    for column in zip(*A):
        mask = [0] * 1000
        for a, b in zip(column, bits):
            mask[a] |= b
        row = [r ^ mask[a] for r, a in zip(row, column)]
    total = sum(bin(r).count("1") for r in row)
    if M % 2 == 1:
        total -= N  # 自分自身
    print(total // 2)


main()
