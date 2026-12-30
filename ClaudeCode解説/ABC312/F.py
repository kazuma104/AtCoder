import sys
input = sys.stdin.readline

N, M = map(int, input().split())
items = [[], [], []]
for _ in range(N):
    t, x = map(int, input().split())
    items[t].append(x)
for group in items:
    group.sort(reverse=True)

one = [0]
for x in items[0][:M]:
    one.append(one[-1] + x)
one += [one[-1]] * (M + 1 - len(one))

two = [0]
uses = 0  # 缶切りを使える残りの回数
i = 0  # 次の缶切り
for x in items[1]:
    if uses == 0:
        if i == len(items[2]):
            break
        uses = items[2][i]
        i += 1
        two.append(two[-1])
    two.append(two[-1] + x)
    uses -= 1
two = two[:M + 1]
two += [two[-1]] * (M + 1 - len(two))
print(max(one[M - k] + two[k] for k in range(M + 1)))
