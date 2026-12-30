def main():
    N = int(input())
    T = input()
    X = T[:N]
    Y = T[N:][::-1]
    # KMP 法: fail[k] = Y の最初の k 文字の、前と後ろで同じ部分の長さ
    fail = [0] * (N + 1)
    fail[0] = -1
    j = -1
    for k in range(N):
        while j >= 0 and Y[k] != Y[j]:
            j = fail[j]
        j += 1
        fail[k + 1] = j
    j = 0
    for k, c in enumerate(X + X):
        while j >= 0 and (j == N or Y[j] != c):
            j = fail[j]
        j += 1
        if j == N:
            i = k - N + 1
            print(T[:i] + T[N + i:])
            print(i)
            return
    print(-1)


main()
