# ABC221 G - Jumping sequence

[問題ページ](https://atcoder.jp/contests/abc221/tasks/abc221_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：45度回して2つの問題に分ける**

## 問題の要約

(0,0) から、N 回ジャンプします。i 回目は、上下左右のどれかに距離 D_i 動きます。ちょうど (A, B) に着けるか判定し、着けるなら方法を1つ答えてください。

- N ≤ 2000、D_i ≤ 1800

## 考え方

### 45度回す

x と y のどちらに動くかを選ぶのは考えにくいので、`p = x + y`、`q = x − y` とします。

| 向き | p | q |
|---|---|---|
| 右 R | +D | +D |
| 左 L | −D | −D |
| 上 U | +D | −D |
| 下 D | −D | +D |

すると、p と q は、**それぞれ関係なく** +D か −D を選べます。

### 部分和の問題

全部の D の合計を S とします。p が `A + B` になるには、「+ を選んだ D の合計」が `(S + A + B) ÷ 2` になればよいです。q も同じです。つまり、「D からいくつか選んで、合計を決まった値にする」という**部分和問題**を2回解きます。

合計は最大360万ですが、Python の大きな整数の**ビット**で「作れる合計の集合」を表せば、`bits | bits << D` で速く計算できます。

### 選び方を戻す

i 個目までの集合を全部残しておきます。最後から順に、「i 個目を選ばなくても作れる」なら選ばず、そうでなければ選びます。

## 小さい例で確認

入力
```text
2 1 1
1 1
```

出力
```text
Yes
RU
```

右に1、上に1で (1, 1) です。順番が逆の UR でも正解です。

## コード

```python
N, A, B = map(int, input().split())
D = list(map(int, input().split()))
S = sum(D)

sums = [1]  # sums[i] の x ビット目 = 最初の i 個で合計 x を作れるか
for d in D:
    sums.append(sums[-1] | sums[-1] << d)


def choose(target):
    # 合計が target になる選び方（選ぶ・選ばないのリスト）
    if target % 2 == 1 or target < 0:
        return None
    target //= 2
    if not sums[N] >> target & 1:
        return None
    result = [False] * N
    for i in range(N - 1, -1, -1):
        if not sums[i] >> target & 1:  # i 個目を選ばないと作れない
            result[i] = True
            target -= D[i]
    return result


P = choose(S + A + B)
Q = choose(S + A - B)
if P is None or Q is None:
    print("No")
else:
    print("Yes")
    name = {(True, True): "R", (False, False): "L", (True, False): "U", (False, True): "D"}
    print("".join(name[x] for x in zip(P, Q)))
```

計算量：O(N × S ÷ 64) ほど

## 間違えやすいところ

- 合計を2で割れないときは作れません。

## 覚えておきたいこと

上下左右の移動は、**45度回す（x+y と x−y）**と、2つの独立な問題になる。
