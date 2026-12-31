# ABC391 B - Seek Grid

[問題ページ](https://atcoder.jp/contests/abc391/tasks/abc391_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重ねる場所を全部試す**

## 問題の要約

N×N のマス目 S の中から、M×M のマス目 T と同じ部分を探し、左上の場所を求めてください（ちょうど 1 つある）。

- M ≤ N ≤ 50

## 考え方

重ねる場所は `(N − M + 1)²` 通りです。行ごとに文字列を切り取って、T と同じかを調べます。

## 小さい例で確認

入力
```text
3 2
#.#
..#
##.
.#
#.
```

出力
```text
2 2
```

2 行 2 列目からが同じです。

## コード

```python
N, M = map(int, input().split())
S = [input() for _ in range(N)]
T = [input() for _ in range(M)]
for a in range(N - M + 1):
    for b in range(N - M + 1):
        if [r[b:b + M] for r in S[a:a + M]] == T:
            print(a + 1, b + 1)
```

計算量：O(N² M²)

## 間違えやすいところ

- 場所の数の `+ 1` を忘れないようにします。

## 覚えておきたいこと

表の一部は、**行を選んで、それぞれを切る**。
