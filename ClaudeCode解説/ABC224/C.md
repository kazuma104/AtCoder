# ABC224 C - Triangle?

[問題ページ](https://atcoder.jp/contests/abc224/tasks/abc224_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一直線かどうか**

## 問題の要約

平面の N 個の点から3つを選びます。三角形になる（面積が 0 でない）選び方は何通りですか。

- N ≤ 300

## 考え方

3つの選び方は約446万通りなので、全部調べられます。

三角形にならないのは、3点が**一直線**に並ぶときです。点 i から見た j と k への向きをくらべます。

```
(xj − xi) × (yk − yi) = (xk − xi) × (yj − yi)
```

なら一直線です。割り算（傾き）を使わないので、正確に判定できます。

## 小さい例で確認

入力
```text
4
0 1
1 3
1 1
-1 -1
```

出力
```text
3
```

4通りのうち、(0,1), (1,3), (−1,−1) だけが一直線です。

## コード

```python
def main():
    N = int(input())
    P = [tuple(map(int, input().split())) for _ in range(N)]
    count = 0
    for i in range(N):
        x, y = P[i]
        vectors = [(a - x, b - y) for a, b in P[i + 1:]]
        for j in range(len(vectors)):
            a, b = vectors[j]
            for c, d in vectors[j + 1:]:
                if a * d != b * c:
                    count += 1
    print(count)


main()
```

計算量：O(N³)

## 間違えやすいところ

- 傾きを小数でくらべると、誤差や、0 で割ることが起こります。

## 覚えておきたいこと

一直線の判定は、**掛け算の式（外積）**で。
