def main():
    S = input()
    n = len(S)
    ans = 0
    for center in range(2 * n - 1):
        l = center // 2
        r = (center + 1) // 2
        different = 0
        while l >= 0 and r < n:
            if S[l] != S[r]:
                different += 1
                if different == 2:
                    break
            ans += 1
            l -= 1
            r += 1
    print(ans)


main()
