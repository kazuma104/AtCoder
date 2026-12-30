# ABC263 C - Monotonically Increasing

[問題ページ](https://atcoder.jp/contests/abc263/tasks/abc263_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：組み合わせを順番に作る**

## 問題の要約

1〜M から N 個を選んだ、小さい順の列を、辞書順に全部出力してください。

- N ≤ M ≤ 10

## 考え方

「小さい順に並んだ列」は、「N 個の数の**選び方**」と同じです。

Python の `itertools.combinations(範囲, N)` は、選び方を**辞書順**に全部作ってくれます。

自分で作るなら、再帰（深さ優先探索）で「1つ前より大きい数を、小さい順に選ぶ」ことを N 回繰り返します。

## 小さい例で確認

入力
```text
2 3
```

出力
```text
1 2
1 3
2 3
```

3個から2個を選ぶ3通りです。

## コード

```python
from itertools import combinations

N, M = map(int, input().split())
for numbers in combinations(range(1, M + 1), N):
    print(*numbers)
```

計算量：O(C(M, N) × N)

## 間違えやすいところ

- `permutations`（順列）を使うと、順番の違うものも出てきてしまいます。

## 覚えておきたいこと

「小さい順の列を全部」は、**組み合わせ** `combinations`。
