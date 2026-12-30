Deg, Dis = map(int, input().split())

directions = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
              "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]
# 風力 0, 1, 2, ..., 11 の風速の上限を10倍したもの
limits = [2, 15, 33, 54, 79, 107, 138, 171, 207, 244, 284, 326]

speed10 = (Dis + 3) // 6  # 風速の10倍(四捨五入ずみ)
W = 0
for limit in limits:
    if speed10 > limit:
        W += 1

if W == 0:
    Dir = "C"
else:
    Dir = directions[(Deg * 10 + 1125) // 2250 % 16]

print(Dir, W)
