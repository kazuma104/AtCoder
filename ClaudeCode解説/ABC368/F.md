# ABC368 F - Dividing Game

[問題ページ](https://atcoder.jp/contests/abc368/tasks/abc368_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：素因数の個数を、石の数と見る**

## 問題の要約

整数の列に対して、2人が交互に「1つ選んで、自分以外の約数に変える」を行います。できなくなった方が負けです。どちらが勝ちますか。

- N ≤ 10^5、2 ≤ A_i ≤ 10^5

## 考え方

A_i の素因数の個数（同じものも数える。12 = 2×2×3 なら 3）を c_i とします。

自分以外の約数に変えると、素因数を1個以上取り除くことになります。しかも、何個でも好きなだけ取り除けます。これは、c_i 個の石の山から、好きな個数を取るのと同じです。

だから、**ニム**になります。全部の c_i の XOR が 0 でなければ先手（Anna）の勝ち、0 なら後手（Bruno）の勝ちです。

素因数の個数は、「一番小さい素因数」の表を使って、`c[x] = c[x ÷ 一番小さい素因数] + 1` で求めます。

## 小さい例で確認

入力
```text
3
2 3 4
```

出力
```text
Anna
```

個数は 1, 1, 2 で、XOR は 2 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
TOP = max(A)
smallest = list(range(TOP + 1))
for p in range(2, int(TOP**0.5) + 1):
    if smallest[p] == p:
        for x in range(p * p, TOP + 1, p):
            if smallest[x] == x:
                smallest[x] = p
count = [0] * (TOP + 1)
for x in range(2, TOP + 1):
    count[x] = count[x // smallest[x]] + 1
result = 0
for a in A:
    result ^= count[a]
print("Anna" if result else "Bruno")
```

計算量：O(A の最大 × log log + N)

## 間違えやすいところ

- 違う素因数の種類の数ではなく、重なりも入れた個数です。

## 覚えておきたいこと

「山から好きなだけ取る」ゲームは**ニム**。何が石の個数にあたるかを見つける。
