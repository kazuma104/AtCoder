from itertools import permutations

c = []
for _ in range(3):
    c += list(map(int, input().split()))
lines = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8),
         (0, 4, 8), (2, 4, 6)]
bad = []  # (同じ 2 マス, 違うマス)
for x, y, z in lines:
    for p, q, r in ((x, y, z), (y, z, x), (z, x, y)):
        if c[p] == c[q]:
            bad.append((p, q, r))
good = total = 0
for time in permutations(range(9)):  # time[マス] = 見る順番
    total += 1
    for p, q, r in bad:
        if time[r] > time[p] and time[r] > time[q]:
            break
    else:
        good += 1
print(f"{good / total:.15f}")
