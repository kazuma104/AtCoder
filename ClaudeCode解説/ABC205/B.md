# ABC205 B - Permutation Check

[問題ページ](https://atcoder.jp/contests/abc205/tasks/abc205_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替えてくらべる**

## 問題の要約

長さ N の列 A が、1〜N の並べ替えなら `Yes`、違えば `No` を出力してください。

## 考え方

小さい順に並べて、`1, 2, …, N` と同じかをくらべます。

A の値は 1 以上 N 以下なので、「全部違うか」だけを調べても分かります。

## 小さい例で確認

入力
```text
5
3 1 2 4 5
```

出力
```text
Yes
```

並べると 1, 2, 3, 4, 5 です。

## コード

```python
N = int(input())
A = sorted(map(int, input().split()))
print("Yes" if A == list(range(1, N + 1)) else "No")
```

計算量：O(N log N)

## 間違えやすいところ

- `range` とリストは、そのままでは等しくなりません。`list(…)` にします。

## 覚えておきたいこと

1〜N の並べ替えを**順列**という。
