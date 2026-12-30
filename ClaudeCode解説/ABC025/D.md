# ABC025 D - 25個の整数

[問題ページ](https://atcoder.jp/contests/abc025/tasks/abc025_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：bitDP**

## 問題の要約

5×5 のマスに 1〜25 を1つずつ入れます。縦や横に並ぶ3つが、小さい順にも大きい順にもならないようにします。いくつかのマスは決まっています。入れ方は何通りか、10^9+7 で割った余りを求めてください。

- 決まっているマスは5個以上

## 考え方

### 小さい数から順に置く

1, 2, 3, ... の順に置くと、条件が簡単になります。

ある数を置くとき、**すでに埋まっているマスにはより小さい数**、**空のマスには後でより大きい数**が入ります。今置くマスの左右を見ると、次のことが分かります。

- 左右の片方だけ埋まっている → 小・今・大 と並び、**禁止**
- 両方埋まっている、または両方空 → 大丈夫

上下も同じです。

### bitDP

どのマスが埋まっているかだけ分かればよいので、25マスを25桁の2進数で表します。

```
dp[埋まっているマスの集合] = そこまでの置き方の数
```

集合は最大 2^25 通りですが、5個以上のマスは置く時期が決まっているので、実際に出てくるのは 2^20 通り以下です。出てくる集合だけを辞書で管理します。

## 小さい例で確認

入力
```text
1 25 2 24 3
23 4 22 5 21
6 20 7 19 8
18 9 17 10 16
11 15 12 14 13
```

出力
```text
1
```

全部決まっていて、どこを見ても「小・大・小」か「大・小・大」になっています。条件を満たすので1通りです。

## コード

```python
import sys

data = list(map(int, sys.stdin.read().split()))
MOD = 10**9 + 7

place = {}  # place[数] = 決まっている場所
for cell, x in enumerate(data):
    if x > 0:
        place[x] = cell
free = [cell for cell in range(25) if data[cell] == 0]

# 各マスについて、同時に調べる「両隣」の組
pairs = []
for cell in range(25):
    i, j = divmod(cell, 5)
    horizontal = vertical = (0, 0)
    if 1 <= j <= 3:
        horizontal = (1 << (cell - 1), 1 << (cell + 1))
    if 1 <= i <= 3:
        vertical = (1 << (cell - 5), 1 << (cell + 5))
    pairs.append(horizontal + vertical)

dp = {0: 1}  # dp[埋まっているマスの集合] = 置き方の数
for number in range(1, 26):
    cells = [place[number]] if number in place else free
    cells = [(1 << cell,) + pairs[cell] for cell in cells]
    new = {}
    for used, ways in dp.items():
        for bit, left, right, up, down in cells:
            if used & bit:
                continue
            # 片方だけ埋まっているなら置けない
            if (not used & left) != (not used & right):
                continue
            if (not used & up) != (not used & down):
                continue
            key = used | bit
            new[key] = (new.get(key, 0) + ways) % MOD
    dp = new

print(sum(dp.values()) % MOD)
```

計算量：O(出てくる集合の数 × 25)

## 間違えやすいところ

- 決まっている数を置く番では、その場所にしか置けません。逆に、決まっている場所にほかの数を置いてもいけません。
- 端のマスには両隣がそろっていないので、その向きの条件は調べません。

## 覚えておきたいこと

大小の条件は、**小さい順に置く**と「埋まっているかどうか」だけの条件になる。
