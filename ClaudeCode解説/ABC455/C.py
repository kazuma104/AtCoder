from collections import Counter

N, K = map(int, input().split())
A = list(map(int, input().split()))
gain = sorted((x * c for x, c in Counter(A).items()), reverse=True)
print(sum(A) - sum(gain[:K]))
