# ABC461 D - Count Subgrid Sum = K

[問題ページ](https://atcoder.jp/contests/abc461/tasks/abc461_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：上下の行を決めて、1列の問題にする**

## 問題の要約

0 と 1 のマス目で、書かれた数の合計がちょうど K になる長方形の個数を求めてください。

- H, W ≤ 500

## 考え方

長方形の**上の行と下の行**を決めます（約 125000 通り）。すると、列ごとの合計だけを見ればよく、「合計が K になる、続いた列の範囲」を数える、1列の問題になります。

左からの累積和 s を作ると、`s_右 − s_左 = K` となる組の個数です。右を動かしながら、「今までに出てきた累積和の回数」を数えておけば、1組につき O(W) です。

全部で `125000 × 500` = 6000 万回くらいです。累積和は、「行 1〜i、列 1〜j の合計」（2次元の累積和）の引き算で求まります。使った回数の表は、使った所だけを 0 にもどします。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 3 2
101
010
```

出力
```text
3
```

1 行目だけの 101 と、2 行を使った 1〜2 列目、2〜3 列目です。

## コード

```python
def main():
    H, W, K = map(int, input().split())
    # total[i][j] = 上から i 行、左から j 列の合計
    total = [[0] * (W + 1)]
    for _ in range(H):
        row = [0]
        s = 0
        for c, up in zip(input(), total[-1][1:]):
            s += c == "1"
            row.append(up + s)
        total.append(row)
    count = [0] * (H * W + 1)
    ans = 0
    for i in range(H):
        top = total[i]
        for k in range(i + 1, H + 1):
            bottom = total[k]
            for j in range(W + 1):
                s = bottom[j] - top[j]
                if s >= K:
                    ans += count[s - K]
                count[s] += 1
            for j in range(W + 1):
                count[bottom[j] - top[j]] = 0
    print(ans)


main()
```

計算量：O(H² W)

## 間違えやすいところ

- K = 0 のときは、自分自身を数えないように、先に数えてから表に加えます。

## 覚えておきたいこと

長方形の数え上げは、**上下を決めて、1列の「合計が K の区間」**にする。
