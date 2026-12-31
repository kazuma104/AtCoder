def main():
    N = int(input())
    H = list(map(int, input().split()))
    best = 1
    for d in range(1, N):
        run = [1] * N
        for i in range(d, N):
            if H[i] == H[i - d]:
                run[i] = run[i - d] + 1
                if run[i] > best:
                    best = run[i]
    print(best)


main()
