N = int(input())
boss = [0, 0] + [int(input()) for _ in range(N - 1)]

members = [[] for _ in range(N + 1)]  # members[i] = i の部下の給料
for i in range(N, 0, -1):
    if members[i]:
        salary = max(members[i]) + min(members[i]) + 1
    else:
        salary = 1
    members[boss[i]].append(salary)

print(salary)  # 最後に計算したのが社長(1番)
