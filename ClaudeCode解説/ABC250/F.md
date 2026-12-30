# ABC250 F - One Fourth

[問題ページ](https://atcoder.jp/contests/abc250/tasks/abc250_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：片方を動かすと、もう片方も同じ向きに動く**

## 問題の要約

凸 N 角形のピザを、隣り合わない2頂点を通る直線で切り、片方を食べます。全体の 1/4 の面積を a、食べる面積を b とするとき、`8 × |a − b|` の最小値を求めてください。

- N ≤ 10^5

## 考え方

### 式の整理

全体の面積の2倍を S、食べる部分の面積の2倍を T とすると、`8a = S`、`8b = 4T` なので、

```
8 × |a − b| = |S − 4T|
```

全部整数で計算できます。

### しゃくとり法

頂点 i から j まで（反時計回り）の部分を食べるとします。i を決めて j を進めると、T は増えていきます。

`4T` が S に届くところが一番良い候補なので、「届くまで j を進める」とし、その直前と直後の値を調べます。i を次に進めるとき、三角形 (i, i+1, j) を引けば T が更新でき、j はもどす必要がありません。

T の更新は、三角形の面積（外積）を足したり引いたりするだけです。

## 小さい例で確認

入力
```text
4
0 0
1 0
1 1
0 1
```

出力
```text
2
```

S = 2、どう切っても T = 1 なので |2 − 4| = 2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    X = data[1::2] * 2
    Y = data[2::2] * 2

    def triangle(a, b, c):  # 三角形の面積の 2 倍
        return abs((X[b] - X[a]) * (Y[c] - Y[a]) - (Y[b] - Y[a]) * (X[c] - X[a]))

    S = sum(triangle(0, i, i + 1) for i in range(1, N - 1))
    best = 10**30
    j = 1
    T = 0  # 頂点 i 〜 j の多角形の面積の 2 倍
    for i in range(N):
        if j < i + 1:
            j = i + 1
            T = 0
        while 4 * T < S and j < i + N - 1:
            T += triangle(i, j, j + 1)
            j += 1
            if j - i <= N - 2:
                best = min(best, abs(S - 4 * T))
        if 2 <= j - i <= N - 2:
            best = min(best, abs(S - 4 * T))
        # 1 つ手前の j
        if 2 <= j - 1 - i:
            best = min(best, abs(S - 4 * (T - triangle(i, j - 1, j))))
        T -= triangle(i, i + 1, j)
    print(best)


main()
```

計算量：O(N)

## 間違えやすいところ

- 小数の 1/4 を使わず、8倍した整数で計算します。

## 覚えておきたいこと

円形に並んだものの「ちょうどよい区間」は、**しゃくとり法**。面積は三角形で足し引きする。
