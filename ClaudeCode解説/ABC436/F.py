def main():
    N = int(input())
    B = list(map(int, input().split()))
    bit = [0] * (N + 1)
    ans = 0
    for b in B:
        i = b
        while i <= N:
            bit[i] += 1
            i += i & -i
        x = 0
        i = b
        while i:
            x += bit[i]
            i &= i - 1
        ans += x * (b - x + 1)
    print(ans)


main()
