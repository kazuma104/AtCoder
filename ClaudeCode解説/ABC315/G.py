def main():
    from math import gcd

    N, A, B, C, X = map(int, input().split())
    g = gcd(A, B)
    a, b = A // g, B // g
    inverse = pow(a, -1, b)
    ans = 0
    R = X
    for _ in range(N):
        R -= C
        if R <= 0:
            break
        if R % g:
            continue
        r = R // g
        high = min(N, (r - b) // a)
        low = max(1, -((b * N - r) // a))  # (r - b * N) / a の切り上げ
        if low > high:
            continue
        first = r % b * inverse % b  # i を b で割った余り
        # low 〜 high の中で、余りが first のものの個数
        ans += (high - first) // b - (low - 1 - first) // b
    print(ans)


main()
