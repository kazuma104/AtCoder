H, W = map(int, input().split())
S = [input() for _ in range(H)]


def around(i, j):
    # 自分と周り8マスのうち、画像の中にあるもの
    return [(y, x) for y in range(max(0, i - 1), min(H, i + 2))
            for x in range(max(0, j - 1), min(W, j + 2))]


# 自分と周りが全部黒なら、元は黒だったことにする
original = [["#" if all(S[y][x] == "#" for y, x in around(i, j)) else "."
             for j in range(W)] for i in range(H)]

# 実際に処理をして確かめる
result = ["".join("#" if any(original[y][x] == "#" for y, x in around(i, j))
                  else "." for j in range(W)) for i in range(H)]

if result == S:
    print("possible")
    for row in original:
        print("".join(row))
else:
    print("impossible")
