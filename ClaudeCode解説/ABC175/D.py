def main():
    N, K = map(int, input().split())
    P = [int(x) - 1 for x in input().split()]
    C = list(map(int, input().split()))

    ans = -float("inf")
    for start in range(N):
        # start から1周して、各マスで得る点数を順に並べる
        gains = []
        pos = start
        while True:
            pos = P[pos]
            gains.append(C[pos])
            if pos == start:
                break

        length = len(gains)
        loop_sum = sum(gains)

        # 1周未満の移動回数 step を全部試し、余った回数で周回する
        prefix = 0
        for step in range(1, min(length, K) + 1):
            prefix += gains[step - 1]
            score = prefix
            if loop_sum > 0:
                score += (K - step) // length * loop_sum
            if score > ans:
                ans = score
    print(ans)


if __name__ == "__main__":
    main()
