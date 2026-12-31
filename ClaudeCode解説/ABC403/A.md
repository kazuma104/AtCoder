# ABC403 A - Odd Position Sum

[問題ページ](https://atcoder.jp/contests/abc403/tasks/abc403_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つおきに足す**

## 問題の要約

列 A の、奇数番目の数の合計を求めてください。

## 考え方

1 番目、3 番目、… は、`A[::2]` で取り出せます。

## 小さい例で確認

入力
```text
7
3 1 4 1 5 9 2
```

出力
```text
14
```

3 + 4 + 5 + 2 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
print(sum(A[::2]))
```

計算量：O(N)

## 間違えやすいところ

- 奇数の値を足すのではなく、奇数番目の値です。

## 覚えておきたいこと

1 つおきは `[::2]`。
