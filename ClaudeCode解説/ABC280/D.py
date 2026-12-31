def main():
    K = int(input())
    ans = 1
    p = 2
    while p * p <= K:
        if K % p == 0:
            e = 0
            while K % p == 0:
                K //= p
                e += 1
            n = 0
            while e > 0:  # p の倍数を順に見る
                n += p
                x = n
                while x % p == 0:
                    x //= p
                    e -= 1
            ans = max(ans, n)
        p += 1
    print(max(ans, K))


main()
