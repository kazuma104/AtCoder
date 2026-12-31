# ABC365 B - Second Best

[問題ページ](https://atcoder.jp/contests/abc365/tasks/abc365_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2番目に大きいものの場所**

## 問題の要約

N 個の違う整数のうち、2 番目に大きいものは何番目にあるか求めてください。

## 考え方

並べ替えて 2 番目に大きい値を求め、`index` でもとの場所を調べます。

## 小さい例で確認

入力
```text
4
8 2 5 1
```

出力
```text
3
```

5 は 3 番目です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
print(A.index(sorted(A)[-2]) + 1)
```

計算量：O(N log N)

## 間違えやすいところ

- `A.sort()` を使うと、もとの順番がなくなってしまいます。

## 覚えておきたいこと

もとを残して並べるのは `sorted`。
