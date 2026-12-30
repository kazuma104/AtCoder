import sys
input = sys.stdin.readline

N, M = map(int, input().split())
cells = []
for _ in range(M):
    x, y, c = input().split()
    cells.append((-int(x), c, int(y)))  # 行の大きい順。同じ行では B が W より先
cells.sort()
right = 0  # 今までの黒の、列番号の最大
ans = "Yes"
for x, c, y in cells:
    if c == "B":
        right = max(right, y)
    elif y <= right:
        ans = "No"
        break
print(ans)
