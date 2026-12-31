# ABC479 A - Odd Index Sum

[問題ページ](https://atcoder.jp/contests/abc479/tasks/abc479_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つおきに足す**

## 問題の要約

列 A の、奇数番目の値の合計を求めてください。

## 考え方

1, 3, 5, … 番目は `A[::2]` です。

## 小さい例で確認

入力
```text
5
1 2 3 4 5
```

出力
```text
9
```

1 + 3 + 5 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
print(sum(A[::2]))
```

計算量：O(N)

## 間違えやすいところ

- `A[1::2]` だと、偶数番目になります。

## 覚えておきたいこと

1 つおきは `[::2]`。
