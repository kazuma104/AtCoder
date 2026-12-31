N, M = map(int, input().split())
bulbs = []
for _ in range(M):
    k, *switches = map(int, input().split())
    bulbs.append(sum(1 << (s - 1) for s in switches))
p = list(map(int, input().split()))

count = 0
for state in range(1 << N):
    if all(bin(state & bulb).count("1") % 2 == parity for bulb, parity in zip(bulbs, p)):
        count += 1
print(count)
