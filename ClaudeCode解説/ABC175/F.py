from heapq import heappush, heappop

N = int(input())
words = []
for _ in range(N):
    s, c = input().split()
    words.append((s, int(c)))

best = {}
heap = []


def push(cost, rest, side):
    if cost < best.get((rest, side), float("inf")):
        best[(rest, side)] = cost
        heappush(heap, (cost, rest, side))


for s, c in words:  # 最初の1つは左に置く
    push(c, s, "L")

answer = -1
while heap:
    cost, rest, side = heappop(heap)
    if cost > best[(rest, side)]:
        continue
    if rest == rest[::-1]:
        answer = cost
        break
    for s, c in words:
        n = min(len(rest), len(s))
        if side == "L":  # 右に s を加える
            if rest[:n] == s[::-1][:n]:
                if len(rest) > n:
                    push(cost + c, rest[n:], "L")
                else:
                    push(cost + c, s[:len(s) - n], "R")
        else:  # 左に s を加える
            if rest[::-1][:n] == s[:n]:
                if len(rest) > n:
                    push(cost + c, rest[:len(rest) - n], "R")
                else:
                    push(cost + c, s[n:], "L")
print(answer)
