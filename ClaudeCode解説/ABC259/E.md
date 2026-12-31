# ABC259 E - LCM on Whiteboard

[問題ページ](https://atcoder.jp/contests/abc259/tasks/abc259_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：その数だけが持つ一番大きい指数**

## 問題の要約

N 個の整数が素因数分解の形で与えられます。1つを選んで 1 に書きかえたとき、全体の最小公倍数としてありうる値は何種類ですか。

- 素因数の合計の個数 ≤ 2×10^5

## 考え方

最小公倍数は、素数ごとに**指数の最大**をとったものです。

i 番目を 1 にして最小公倍数が変わるのは、「i 番目**だけ**が、ある素数の最大の指数を持っている」ときです。

- そのような素数を持つ i → 最小公倍数が変わる。しかも、i が違えば減る素数が違うので、値も全部違う
- 持たない i → 元の最小公倍数のまま

だから、答えは「変わる i の個数」に、変わらない i が1つでもあれば 1 を足したものです。

## 小さい例で確認

入力
```text
3
1
2 1
2
2 2
3 1
1
3 1
```

出力
```text
2
```

2, 12, 3 です。12 を消すと 6、ほかを消すと 12 のままです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    pos = 1
    best = {}  # 素数 → (最大の指数, 持っている数の番号。2 つ以上なら -1)
    for i in range(N):
        m = data[pos]
        pos += 1
        for _ in range(m):
            p, e = data[pos], data[pos + 1]
            pos += 2
            if p not in best or best[p][0] < e:
                best[p] = (e, i)
            elif best[p][0] == e:
                best[p] = (e, -1)
    changed = {i for e, i in best.values() if i >= 0}
    print(len(changed) + (1 if len(changed) < N else 0))


main()
```

計算量：O(素因数の合計の個数)

## 間違えやすいところ

- 指数は 10^9 までなので、本当に最小公倍数を計算することはできません。

## 覚えておきたいこと

最小公倍数は「素数ごとの指数の最大」。1つ消して変わるのは、**ただ1人の最大**のときだけ。
