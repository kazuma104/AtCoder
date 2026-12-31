from collections import Counter

N = int(input())
count = Counter(map(int, input().split()))
ans = [count[x] for x in sorted(count, reverse=True)]
ans += [0] * (N - len(ans))
print("\n".join(map(str, ans)))
