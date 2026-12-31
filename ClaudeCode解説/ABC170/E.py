import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, Q = map(int, input().split())
SIZE = 2 * 10**5 + 1
rate = [0] * (N + 1)
place = [0] * (N + 1)  # 今いる幼稚園
schools = [[] for _ in range(SIZE)]
for i in range(1, N + 1):
    rate[i], place[i] = map(int, input().split())
    heappush(schools[place[i]], (-rate[i], i))


def strongest(s):
    # 幼稚園 s の最大レート（誰もいなければ 0）
    heap = schools[s]
    while heap and place[heap[0][1]] != s:  # もういない幼児
        heappop(heap)
    return -heap[0][0] if heap else 0


tops = []
for s in range(SIZE):
    if schools[s]:
        heappush(tops, (strongest(s), s))

for _ in range(Q):
    c, d = map(int, input().split())
    old = place[c]
    place[c] = d
    heappush(schools[d], (-rate[c], c))
    for s in (old, d):
        value = strongest(s)
        if value > 0:
            heappush(tops, (value, s))
    while tops[0][0] != strongest(tops[0][1]):  # 古い情報
        heappop(tops)
    print(tops[0][0])
