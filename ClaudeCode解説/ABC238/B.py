N = int(input())
cuts = [0, 360]
x = 0
for a in map(int, input().split()):
    x = (x + a) % 360
    cuts.append(x)
cuts.sort()
print(max(cuts[i + 1] - cuts[i] for i in range(N + 1)))
