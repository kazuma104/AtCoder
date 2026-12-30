def main():
    S = input()
    T = input()
    A = S + "#" + T
    n = len(A)
    z = [0] * n
    l = r = 0  # A[l:r] が先頭と一致している
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        k = z[i]
        while i + k < n and A[k] == A[i + k]:
            k += 1
        z[i] = k
        if i + k > r:
            l, r = i, i + k

    z = z[len(S) + 1:]
    count = 0
    now = 0  # count 回で行ける一番遠い所
    far = 0  # あと 1 回で行ける一番遠い所
    for i in range(len(T)):
        if i + z[i] > far:
            far = i + z[i]
        if i == now:  # もう 1 回必要
            if far == i:
                print(-1)
                return
            count += 1
            now = far
            if now >= len(T):
                break
    print(count)


main()
