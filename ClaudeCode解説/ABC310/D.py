N, T, M = map(int, input().split())
bad = [set() for _ in range(N)]
for _ in range(M):
    a, b = map(int, input().split())
    bad[b - 1].add(a - 1)
teams = []


def search(i):
    if i == N:
        return 1 if len(teams) == T else 0
    count = 0
    for team in teams:
        if not bad[i] & team:
            team.add(i)
            count += search(i + 1)
            team.discard(i)
    if len(teams) < T:
        teams.append({i})
        count += search(i + 1)
        teams.pop()
    return count


print(search(0))
