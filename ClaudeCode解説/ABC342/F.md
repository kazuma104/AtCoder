# ABC342 F - Black Jack

[問題ページ](https://atcoder.jp/contests/abc342/tasks/abc342_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ディーラーの確率を先に求め、x の大きい方から決める**

## 問題の要約

D 面サイコロを使います。あなたは好きなだけ振って、目の合計 x を作ります。その後、ディーラーは、合計 y が L 以上になるまで振ります。x > N なら負け、そうでなくて `y > N` か `x > y` なら勝ちです。最適に行動したときの勝率を求めてください。

- L ≤ N ≤ 2×10^5

## 考え方

### ディーラー

`p[y]` = ディーラーの合計が、途中で y になる確率とします。y < L の間だけ振り続けるので、

```
p[y] = （ p[y − D] 〜 p[y − 1] のうち、L より小さい番号のものの合計 ） ÷ D
```

です。累積和で、1つ O(1) で計算できます。最後の合計が y になる確率は、y ≥ L の `p[y]` です。

### あなた

x で止めたときの勝率は、

```
stop[x] = （y > N の確率） + （L ≤ y < x の確率）
```

です。x から最適に行動したときの勝率を `win[x]` とすると、もう1回振るときは、次の D 個の win の平均なので、

```
win[x] = max( stop[x], (win[x+1] + … + win[x+D]) ÷ D )
```

です（N より大きい x の win は 0）。x の大きい方から、合計を1つずつずらしながら計算します。答えは win[0] です。

## 小さい例で確認

入力
```text
3 2 2
```

出力
```text
0.468750000000000
```

公式の例と同じです。

## コード

```python
def main():
    N, L, D = map(int, input().split())
    p = [0.0] * (L + D + 1)
    p[0] = 1.0
    window = 0.0  # 直前の D 個のうち、L より小さい番号の p の合計
    for y in range(1, L + D):
        if y - 1 < L:
            window += p[y - 1]
        if y - 1 - D >= 0:
            window -= p[y - 1 - D]
        p[y] = window / D
    final = [0.0] * (N + 2)  # 最後の合計が y になる確率
    bust = 0.0  # y > N の確率
    for y in range(L, L + D):
        if y > N:
            bust += p[y]
        else:
            final[y] = p[y]
    stop = [bust] * (N + 1)
    for x in range(1, N + 1):
        stop[x] = stop[x - 1] + final[x - 1]
    win = [0.0] * (N + D + 2)
    window = 0.0
    for x in range(N, -1, -1):
        # window = win[x+1] + … + win[x+D]
        window += win[x + 1] - win[x + D + 1]
        win[x] = max(stop[x], window / D)
    print(f"{win[0]:.15f}")


main()
```

計算量：O(N + D)

## 間違えやすいところ

- ディーラーは、L 以上になったらもう振りません。L 以上の p から先に広げてはいけません。

## 覚えておきたいこと

「続けるか止めるか」は、**後ろから**、「止めたとき」と「続けたとき」の大きい方を選ぶ。
