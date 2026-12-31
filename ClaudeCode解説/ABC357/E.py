N = int(input())
A = [int(a) - 1 for a in input().split()]
degree = [0] * N
for a in A:
    degree[a] += 1
order = [v for v in range(N) if degree[v] == 0]
for v in order:
    a = A[v]
    degree[a] -= 1
    if degree[a] == 0:
        order.append(a)
reach = [0] * N
for s in range(N):
    if degree[s] > 0 and reach[s] == 0:  # まだ見ていない輪
        cycle = [s]
        v = A[s]
        while v != s:
            cycle.append(v)
            v = A[v]
        for v in cycle:
            reach[v] = len(cycle)
for v in reversed(order):
    reach[v] = reach[A[v]] + 1
print(sum(reach))
