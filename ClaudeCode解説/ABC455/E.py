N = int(input())
S = input()


def pairs(values):  # 同じ値の組の個数
    count = {}
    total = 0
    for v in values:
        c = count.get(v, 0)
        total += c
        count[v] = c + 1
    return total


a = b = c = 0
history = [(0, 0, 0)]
for x in S:
    if x == "A":
        a += 1
    elif x == "B":
        b += 1
    else:
        c += 1
    history.append((a, b, c))
two = pairs([a - b for a, b, c in history])
two += pairs([b - c for a, b, c in history])
two += pairs([c - a for a, b, c in history])
three = pairs([(a - b, b - c) for a, b, c in history])
print(N * (N + 1) // 2 - two + 2 * three)
