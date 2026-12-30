s = input()
x, y = map(int, input().split())

runs = [len(part) for part in s.split("T")]


def reachable(start, steps):
    # start から始めて、各 step を +/- のどちらかに進めて行ける位置
    positions = {start}
    for d in steps:
        if d > 0:
            positions = {p + d for p in positions} | {p - d for p in positions}
    return positions


ok_x = x in reachable(runs[0], runs[2::2])  # 最初は必ず右へ
ok_y = y in reachable(0, runs[1::2])
print("Yes" if ok_x and ok_y else "No")
