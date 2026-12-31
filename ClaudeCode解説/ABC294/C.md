# ABC294 C - Merge Sequences

[問題ページ](https://atcoder.jp/contests/abc294/tasks/abc294_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：まとめて並べ替えて、番号を引く**

## 問題の要約

小さい順に並んだ列 A と B を合わせて、小さい順に並べ替えた列を C とします。A と B のそれぞれの数が、C の何番目かを答えてください（同じ数はない）。

- N, M ≤ 10^5

## 考え方

A と B をつなげて並べ替え、「数 → 何番目か」の辞書を作ります。同じ数がないので、辞書で1つに決まります。

後は、A と B の数を順に辞書で引くだけです。

## 小さい例で確認

入力
```text
2 3
3 14
1 5 9
```

出力
```text
2 5
1 3 4
```

C = 1, 3, 5, 9, 14 です。

## コード

```python
N, M = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
place = {x: i for i, x in enumerate(sorted(A + B), 1)}
print(*[place[a] for a in A])
print(*[place[b] for b in B])
```

計算量：O((N + M) log(N + M))

## 間違えやすいところ

- `list.index` で場所を探すと、毎回全体を見るので遅すぎます。

## 覚えておきたいこと

「何番目か」をたくさん聞かれたら、**値 → 番号の辞書**を作る。
