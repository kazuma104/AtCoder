# ABC067 B - Snake Toy

[問題ページ](https://atcoder.jp/contests/abc067/tasks/abc067_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい順に K 個**

## 問題の要約

N 本の棒の長さがあります。K 本選んだときの、長さの合計の最大を求めてください。

## 考え方

大きい順に並べて、先頭の K 本を足します。小さい棒を選んでいたら、選んでいない大きい棒と交換した方が長くなるからです。

## 小さい例で確認

入力
```text
5 3
1 2 3 4 5
```

出力
```text
12
```

5 + 4 + 3 = 12 です。

## コード

```python
N, K = map(int, input().split())
l = sorted(map(int, input().split()), reverse=True)
print(sum(l[:K]))
```

計算量：O(N log N)

## 間違えやすいところ

- `sorted` は、何もつけないと小さい順に並びます。

## 覚えておきたいこと

K 個の合計の最大は、**大きい順に K 個**。
