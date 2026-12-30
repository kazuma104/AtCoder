# ABC236 D - Dance

[問題ページ](https://atcoder.jp/contests/abc236/tasks/abc236_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番小さい人の相手を決める**

## 問題の要約

2N 人を N 個の2人組に分けます。組 (i, j) の相性は A_ij です。全部の組の相性の XOR の最大値を求めてください。

- N ≤ 8

## 考え方

2人組の分け方は、16人のとき `15 × 13 × 11 × ... × 1` = 約203万通りです。これなら全部試せます。

同じ分け方を何度も調べないように、「**まだ組んでいない人の中で、一番番号の小さい人**」の相手を順に決めていきます。

再帰の関数で、残っている人のリストと、今までの XOR を渡します。計算が多いので、**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
2
4 0 1
5 3
2
```

出力
```text
6
```

(1,2) と (3,4) で 4 XOR 2 = 6 です。

## コード

```python
def main():
    N = int(input())
    A = [[0] * (i + 1) + list(map(int, input().split())) for i in range(2 * N - 1)]

    def search(rest, value):
        # rest は残っている人（番号の小さい順）
        first = A[rest[0]]
        if len(rest) == 2:
            return value ^ first[rest[1]]
        best = 0
        for k in range(1, len(rest)):
            x = search(rest[1:k] + rest[k + 1:], value ^ first[rest[k]])
            if x > best:
                best = x
        return best

    print(search(list(range(2 * N)), 0))


main()
```

計算量：O((2N−1) × (2N−3) × … × 1)

## 間違えやすいところ

- 入力は、i 行目に j > i の分だけが並んでいます。

## 覚えておきたいこと

2人組に分ける全探索は、**一番小さい人の相手**を決めていく。
