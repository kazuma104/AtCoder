N = int(input())
numbers = [0]
for k in range(60):
    if N >> k & 1:
        numbers += [x + (1 << k) for x in numbers]
print("\n".join(map(str, numbers)))
