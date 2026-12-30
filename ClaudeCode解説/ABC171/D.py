import sys
input = sys.stdin.readline


def main():
    N = int(input())
    A = list(map(int, input().split()))
    Q = int(input())

    # count[x] = 値 x の個数
    count = [0] * (10**5 + 1)
    for a in A:
        count[a] += 1

    total = sum(A)
    for _ in range(Q):
        B, C = map(int, input().split())
        # B が count[B] 個あり、1個につき (C - B) だけ合計が変わる
        total += (C - B) * count[B]
        count[C] += count[B]
        count[B] = 0
        print(total)


if __name__ == "__main__":
    main()
