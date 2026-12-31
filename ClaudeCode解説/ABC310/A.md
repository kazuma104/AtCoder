# ABC310 A - Order Something Else

[問題ページ](https://atcoder.jp/contests/abc310/tasks/abc310_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：安い方を選ぶ**

## 問題の要約

ドリンクは P 円、または、料理（D_i 円）を 1 つ一緒に注文すれば Q 円です。払う金額の最小を求めてください。

## 考え方

割引を使うなら、一番安い料理を選ぶのがよいです。`min(P, Q + min(D))` が答えです。

## 小さい例で確認

入力
```text
3 100 50
60 20 40
```

出力
```text
70
```

50 + 20 です。

## コード

```python
N, P, Q = map(int, input().split())
print(min(P, Q + min(map(int, input().split()))))
```

計算量：O(N)

## 間違えやすいところ

- 割引を使わない方が安いこともあります。

## 覚えておきたいこと

選び方ごとの最小を出してから、**全体の最小**を取る。
