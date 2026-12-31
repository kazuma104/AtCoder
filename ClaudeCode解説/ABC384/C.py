points = list(map(int, input().split()))
people = []
for bits in range(1, 32):
    chosen = [i for i in range(5) if bits >> i & 1]
    score = sum(points[i] for i in chosen)
    name = "".join("ABCDE"[i] for i in chosen)
    people.append((-score, name))
people.sort()
for _, name in people:
    print(name)
