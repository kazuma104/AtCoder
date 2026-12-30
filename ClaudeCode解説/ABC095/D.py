import sys
input = sys.stdin.readline

N, C = map(int, input().split())
sushi = [tuple(map(int, input().split())) for _ in range(N)]


def best(items):
    # one[i] = i 個目まで行くときの、片道の最大（round_trip は往復）
    one, round_trip = [0], [0]
    calories = 0
    for x, v in items:
        calories += v
        one.append(max(one[-1], calories - x))
        round_trip.append(max(round_trip[-1], calories - 2 * x))
    return one, round_trip


one_a, round_a = best(sushi)
one_b, round_b = best([(C - x, v) for x, v in reversed(sushi)])

ans = 0
for i in range(N + 1):
    ans = max(ans, round_a[i] + one_b[N - i], one_a[i] + round_b[N - i])
print(ans)
