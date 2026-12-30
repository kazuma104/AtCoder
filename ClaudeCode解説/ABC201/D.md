# ABC201 D - Game in Momotetsu World

[問題ページ](https://atcoder.jp/contests/abc201/tasks/abc201_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：自分の得点 − 相手の得点**

## 問題の要約

マス目の左上から、高橋と青木が交互に駒を右か下に動かします。移動先が + なら動かした人が +1 点、− なら −1 点です。両者が最善のとき、どちらが勝ちますか。

- H, W ≤ 2000

## 考え方

2人の得点を別々に考えず、「**今動かす人の得点 − 相手の得点**」の差だけを考えます。

`dp[i][j]` = 駒が (i, j) にあるとき、これから動かす人が得られる差の最大

次のマスへ動かすと、そのマスの点をもらい、その後は相手の番です。相手の番での差は「相手 − 自分」なので、**引き算**します。

```
dp[i][j] = max(移動先の点 − dp[移動先])
```

右下のマスは 0 で、右下から逆向きに計算します。

`dp[1][1]` がプラスなら高橋、マイナスなら青木の勝ちです。マスが多いので、**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
2 2
-+
+-
```

出力
```text
Takahashi
```

高橋が +1 点、次に青木が −1 点となるので、高橋の勝ちです。

## コード

```python
H, W = map(int, input().split())
A = [[1 if c == "+" else -1 for c in input()] for _ in range(H)]
MINUS = -10**9

dp = [0] * W  # 1つ下の行の結果
for i in range(H - 1, -1, -1):
    new = [0] * W
    for j in range(W - 1, -1, -1):
        best = MINUS
        if i < H - 1:
            best = A[i + 1][j] - dp[j]
        if j < W - 1:
            best = max(best, A[i][j + 1] - new[j + 1])
        new[j] = best if best > MINUS else 0
    dp = new

if dp[0] > 0:
    print("Takahashi")
elif dp[0] < 0:
    print("Aoki")
else:
    print("Draw")
```

計算量：O(HW)

## 間違えやすいところ

- 最初のマスの点は、誰ももらいません。

## 覚えておきたいこと

2人のゲームは、**「自分 − 相手」の差**を、最後から計算する。
