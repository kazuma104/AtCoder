import sys
input = sys.stdin.readline


def to_minutes(hhmm):
    return int(hhmm[:2]) * 60 + int(hhmm[2:])


def to_hhmm(cell):
    minutes = cell * 5
    return f"{minutes // 60:02}{minutes % 60:02}"


N = int(input())
diff = [0] * 289  # 5分ごとのマス。288 は 24:00
for _ in range(N):
    s, e = input().strip().split("-")
    diff[to_minutes(s) // 5] += 1  # 切り捨て
    diff[(to_minutes(e) + 4) // 5] -= 1  # 切り上げ

raining = 0  # 今降っている雨の件数
for cell in range(289):
    before = raining
    raining += diff[cell]
    if before == 0 and raining > 0:
        start = cell
    if before > 0 and raining == 0:
        print(to_hhmm(start) + "-" + to_hhmm(cell))
