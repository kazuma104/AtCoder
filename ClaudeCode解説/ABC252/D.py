from collections import Counter

N = int(input())
A = list(map(int, input().split()))
count = Counter(A)
smaller = 0
ans = 0
for v in sorted(count):
    c = count[v]
    ans += smaller * c * (N - smaller - c)
    smaller += c
print(ans)
