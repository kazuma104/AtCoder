N = int(input())
a = [0] + list(map(int, input().split()))
k = 0
ans = 0
for i in range(1, N + 1):
    if a[i] == i:
        k += 1
    elif a[i] > i and a[a[i]] == i:
        ans += 1
print(ans + k * (k - 1) // 2)
