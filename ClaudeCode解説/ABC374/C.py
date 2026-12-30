N = int(input())
K = list(map(int, input().split()))
total = sum(K)
sums = {0}  # グループ A の人数としてありえる値
for k in K:
    sums |= {s + k for s in sums}
print(min(max(s, total - s) for s in sums))
