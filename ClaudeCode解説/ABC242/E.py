import sys
input = sys.stdin.readline

MOD = 998244353
for _ in range(int(input())):
    N = int(input())
    S = input().strip()
    half = S[:(N + 1) // 2]
    ans = 0
    for c in half:
        ans = (ans * 26 + ord(c) - 65) % MOD
    palindrome = half + half[:N // 2][::-1]
    if palindrome <= S:
        ans += 1
    print(ans % MOD)
