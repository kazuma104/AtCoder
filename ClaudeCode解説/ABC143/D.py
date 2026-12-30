N = int(input())
L = sorted(map(int, input().split()))
count = 0
for k in range(2, N):  # L[k] を一番長い棒にする
    c = L[k]
    l, r = 0, k - 1
    while l < r:
        if L[l] + L[r] > c:
            count += r - l
            r -= 1
        else:
            l += 1
print(count)
