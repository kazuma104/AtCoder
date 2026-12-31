# ABC047 B - すぬけ君の塗り絵 2 イージー

[問題ページ](https://atcoder.jp/contests/abc047/tasks/abc047_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残っている長方形の4つの辺を持つ**

## 問題の要約

左下 (0, 0)、右上 (W, H) の長方形があります。N 個の点 (x, y) と番号 a があり、a = 1 なら x より左、2 なら x より右、3 なら y より下、4 なら y より上を黒くぬります。白く残った部分の面積を求めてください。

- N ≤ 100

## 考え方

白い部分は、いつも**長方形**です。左右のはし `left, right` と、上下のはし `low, high` を持てば十分です。

- a = 1：左はしが x まで動く → `left = max(left, x)`
- a = 2：右はしが x まで動く → `right = min(right, x)`
- a = 3, 4：上下も同じ

最後の面積は、幅 × 高さです。全部ぬられてマイナスになったときは 0 とします。

## 小さい例で確認

入力
```text
5 4 2
2 1 1
3 3 4
```

出力
```text
9
```

x が 2〜5、y が 0〜3 の部分が残ります。

## コード

```python
W, H, N = map(int, input().split())
left, right, low, high = 0, W, 0, H
for _ in range(N):
    x, y, a = map(int, input().split())
    if a == 1:
        left = max(left, x)
    elif a == 2:
        right = min(right, x)
    elif a == 3:
        low = max(low, y)
    else:
        high = min(high, y)
print(max(0, right - left) * max(0, high - low))
```

計算量：O(N)

## 間違えやすいところ

- 幅も高さもマイナスのとき、そのまま掛けるとプラスになってしまいます。

## 覚えておきたいこと

残る部分が長方形なら、**4 つのはしだけ**を持つ。
