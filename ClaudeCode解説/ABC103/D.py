import sys
input = sys.stdin.readline

N, M = map(int, input().split())
requests = sorted((tuple(map(int, input().split())) for _ in range(M)), key=lambda r: r[1])

count = 0
last = 0  # 最後に取り除いた橋
for a, b in requests:
    if last < a:  # 区間の中に、取り除いた橋がない
        last = b - 1
        count += 1
print(count)
