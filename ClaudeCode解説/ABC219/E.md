# ABC219 E - Moat

[問題ページ](https://atcoder.jp/contests/abc219/tasks/abc219_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：囲む形を全部試す**

## 問題の要約

4×4 のマスのうち、いくつかに村があります。全部の村を中に含む、自分と交わらない多角形のお堀は、何通りありますか。

## 考え方

お堀の形は、「**どのマスを中に入れるか**」で決まります。マスは16個なので、選び方は `2^16` = 65536 通りです。全部試します。

正しいお堀になる条件は、

1. 村のあるマスを全部含む
2. 中のマスが、上下左右で**全部つながっている**
3. 外のマスも、周りの外側を含めて**全部つながっている**（中に穴がない）

2 と 3 を調べるために、周りに1マス分の外側を付けた 6×6 のマス目を考えます。マスの集合を整数のビットで表すと、「上下左右に広げる」操作が、シフトだけで一度にできます。

## 小さい例で確認

入力
```text
1 0 0 0
0 0 0 0
0 0 0 0
0 0 0 1
```

出力
```text
1799
```

左上と右下を両方含む形を数えます。

## コード

```python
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
```

計算量：O(2^16 × 広げる回数)

## 間違えやすいところ

- 角だけで触れている形も、条件3（外側が上下左右でつながっている）で正しく除けます。

## 覚えておきたいこと

小さいマス目の形は、**中に入れるマスを全部試して**、つながりを調べる。
