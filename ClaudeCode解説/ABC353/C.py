N = int(input())
A = sorted(map(int, input().split()))
P = 10**8
pairs = 0
l, r = 0, N - 1
while l < r:
    if A[l] + A[r] >= P:  # r と、l 〜 r-1 の全部
        pairs += r - l
        r -= 1
    else:
        l += 1
print(sum(A) * (N - 1) - pairs * P)
