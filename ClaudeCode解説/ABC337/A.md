# ABC337 A - Scoreboard

[問題ページ](https://atcoder.jp/contests/abc337/tasks/abc337_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：合計をくらべる**

## 問題の要約

N 試合の得点が、チームごとに与えられます。合計の多い方を `Takahashi`, `Aoki` で、同じなら `Draw` を出力してください。

## 考え方

2 つの合計を計算してくらべます。

## 小さい例で確認

入力
```text
4
10 2
10 1
10 2
3 2
```

出力
```text
Takahashi
```

33 対 7 です。

## コード

```python
N = int(input())
x = y = 0
for _ in range(N):
    a, b = map(int, input().split())
    x += a
    y += b
if x > y:
    print("Takahashi")
elif x < y:
    print("Aoki")
else:
    print("Draw")
```

計算量：O(N)

## 間違えやすいところ

- 勝った試合の数ではなく、点の合計です。

## 覚えておきたいこと

3 つの場合は `if / elif / else`。
