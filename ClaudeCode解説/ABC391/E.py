N = int(input())
value = list(map(int, input()))
cost = [1] * len(value)
while len(value) > 1:
    new_value = []
    new_cost = []
    for i in range(0, len(value), 3):
        v = 1 if value[i] + value[i + 1] + value[i + 2] >= 2 else 0
        c = sorted([cost[j] for j in range(i, i + 3) if value[j] == v])
        new_value.append(v)
        new_cost.append(c[0] + c[1] if len(c) == 3 else c[0])
    value, cost = new_value, new_cost
print(cost[0])
