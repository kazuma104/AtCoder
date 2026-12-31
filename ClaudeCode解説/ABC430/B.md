# ABC430 B - Count Subgrid

[問題ページ](https://atcoder.jp/contests/abc430/tasks/abc430_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：切り取って集合に入れる**

## 問題の要約

N×N の白黒のマス目から、M×M の部分を切り取ります。塗られ方は何種類あるか求めてください。

- N ≤ 10

## 考え方

切り取る場所は `(N − M + 1)²` 通りです。それぞれを行の組（タプル）にして、集合に入れます。

## 小さい例で確認

入力
```text
3 2
#.#
##.
#.#
```

出力
```text
4
```

4 つとも違います。

## コード

```python
N, M = map(int, input().split())
S = [input() for _ in range(N)]
seen = set()
for i in range(N - M + 1):
    for j in range(N - M + 1):
        seen.add(tuple(r[j:j + M] for r in S[i:i + M]))
print(len(seen))
```

計算量：O(N² M²)

## 間違えやすいところ

- リストは集合に入れられないので、タプルにします。

## 覚えておきたいこと

種類を数えるのは、**集合の大きさ**。
