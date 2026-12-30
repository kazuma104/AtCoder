from collections import Counter

n = int(input())
v = input().split()


def top2(values):
    # (数, 個数) を多い順に2つ。足りなければ個数 0 で埋める
    return (Counter(values).most_common(2) + [("なし", 0)])[:2]


odd = top2(v[0::2])
even = top2(v[1::2])
if odd[0][0] != even[0][0]:
    keep = odd[0][1] + even[0][1]
else:
    keep = max(odd[0][1] + even[1][1], odd[1][1] + even[0][1])
print(n - keep)
