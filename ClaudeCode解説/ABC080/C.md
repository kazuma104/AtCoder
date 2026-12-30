# ABC080 C - Shopping Street

[問題ページ](https://atcoder.jp/contests/abc080/tasks/abc080_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：bit全探索**

## 問題の要約

10個の時間帯から、店を開く時間帯を1つ以上選びます。N 個の店それぞれについて、同時に開いている時間帯の個数で利益が決まります。利益の合計の最大値を求めてください。

## 考え方

選び方は 2^10 − 1 = 1023 通りです。N = 100 なので、全部試せます。

時間帯の選び方を、10桁の2進数で表します。店 i の営業時間も同じように2進数で表しておくと、**同時に開いている時間帯**は AND（`&`）で求まります。その中の1の個数を数えれば c_i です。

## 小さい例で確認

入力
```text
1
1 1 0 0 0 0 0 0 0 0
0 -5 3 0 0 0 0 0 0 0 0
```

出力
```text
3
```

1つ目と2つ目の時間帯で開くと c = 2 で、利益は 3 です。

## コード

```python
N = int(input())
F = [int(input().replace(" ", ""), 2) for _ in range(N)]
P = [list(map(int, input().split())) for _ in range(N)]

best = -float("inf")
for mine in range(1, 1 << 10):  # 0（全部閉店）は不可
    profit = 0
    for shop, table in zip(F, P):
        both = bin(mine & shop).count("1")  # 両方が開いている時間帯の数
        profit += table[both]
    best = max(best, profit)
print(best)
```

計算量：O(2^10 × N)

## 間違えやすいところ

- 利益が負になることもあるので、最初の値を 0 にしてはいけません。
- 全部閉店（0）は選べません。

## 覚えておきたいこと

「開く・閉じる」のような状態は**2進数**で持つと、重なりを `&` で計算できる。
