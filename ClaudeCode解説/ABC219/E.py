village = 0
A = [input().split() for _ in range(4)]
cells = []  # 6×6 の中の、4×4 のマスの場所
for i in range(4):
    for j in range(4):
        cells.append(1 << ((i + 1) * 6 + j + 1))
        if A[i][j] == "1":
            village |= cells[-1]

ALL = (1 << 36) - 1
LEFT = sum(1 << (6 * i) for i in range(6))  # 左端の列
NOT_LEFT = ALL ^ LEFT
NOT_RIGHT = ALL ^ (LEFT << 5)


def connected(area):
    # area のマスが全部つながっているか
    reach = area & -area
    while True:
        wider = reach | reach << 6 | reach >> 6
        wider |= (reach & NOT_RIGHT) << 1 | (reach & NOT_LEFT) >> 1
        wider &= area
        if wider == reach:
            return reach == area
        reach = wider


count = 0
areas = [0]
for c in cells:
    areas += [a | c for a in areas]
for area in areas:
    if area & village == village:
        if connected(area) and connected(ALL ^ area):
            count += 1
print(count)
