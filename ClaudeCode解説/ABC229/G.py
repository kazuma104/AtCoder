S = input()
K = int(input())
q = []
for i, c in enumerate(S):
    if c == "Y":
        q.append(i - len(q))
total = [0]
for x in q:
    total.append(total[-1] + x)


def cost(l, r):
    # 番号 l 〜 r-1 の Y を続けるための回数
    m = (l + r) // 2
    left = q[m] * (m - l) - (total[m] - total[l])
    right = (total[r] - total[m]) - q[m] * (r - m)
    return left + right


best = 0
r = 0
for l in range(len(q)):
    r = max(r, l + 1)
    while r < len(q) and cost(l, r + 1) <= K:
        r += 1
    best = max(best, r - l)
print(best)
