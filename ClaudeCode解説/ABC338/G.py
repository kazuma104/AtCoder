def main():
    MOD = 998244353
    n = A = B = C = 0
    ans = 0
    for ch in input():
        if ch == "+":
            A = (A + C) % MOD
            B = n
            C = 0
        elif ch == "*":
            B = C
            C = 0
        else:
            n += 1
            B += 1
            C = (10 * C + int(ch) * B) % MOD
            ans += A + C
    print(ans % MOD)


main()
