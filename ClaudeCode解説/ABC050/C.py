N = int(input())
A = list(map(int, input().split()))

expected = sorted(abs(i - (N - 1 - i)) for i in range(N))
if sorted(A) == expected:
    print(pow(2, N // 2, 10**9 + 7))
else:
    print(0)
