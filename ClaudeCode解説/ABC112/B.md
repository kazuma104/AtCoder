# ABC112 B - Time Limit Exceeded

[問題ページ](https://atcoder.jp/contests/abc112/tasks/abc112_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：条件に合うものの最小**

## 問題の要約

N 個の経路に、コスト c と時間 t があります。時間が T 以内の経路のうち、最小のコストを求めてください。1 つもなければ `TLE` を出力します。

## 考え方

答えを、最初は「とても大きい数」にしておきます。t が T 以下の経路だけを見て、小さい方に直していきます。

最後まで大きい数のままなら、1 つもなかったということです。

## 小さい例で確認

入力
```text
3 70
7 60
1 80
4 50
```

出力
```text
4
```

時間内は 7 と 4 です。

## コード

```python
N, T = map(int, input().split())
best = 10**9
for _ in range(N):
    c, t = map(int, input().split())
    if t <= T:
        best = min(best, c)
print("TLE" if best == 10**9 else best)
```

計算量：O(N)

## 間違えやすいところ

- 空のリストに `min` を使うと、エラーになります。

## 覚えておきたいこと

最小を探すときは、**とても大きい数**から始める。
