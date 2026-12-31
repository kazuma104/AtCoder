# ABC355 B - Piano 2

[問題ページ](https://atcoder.jp/contests/abc355/tasks/abc355_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べてとなりを見る**

## 問題の要約

数の列 A と B（全部違う数）を合わせて小さい順に並べます。A の数が 2 つ続くところがあれば `Yes`、なければ `No` を出力してください。

## 考え方

合わせて並べ替え、となり同士が両方とも A の数かを調べます。A を集合にしておくと、すぐに調べられます。

## 小さい例で確認

入力
```text
3 2
3 2 5
4 1
```

出力
```text
Yes
```

1, 2, 3, 4, 5 の 2 と 3 です。

## コード

```python
N, M = map(int, input().split())
A = set(map(int, input().split()))
B = set(map(int, input().split()))
C = sorted(A | B)
print("Yes" if any(C[i] in A and C[i + 1] in A for i in range(N + M - 1)) else "No")
```

計算量：O((N + M) log (N + M))

## 間違えやすいところ

- B の数が 2 つ続いても関係ありません。

## 覚えておきたいこと

「並べたときのとなり」は、**並べ替えて調べる**。
