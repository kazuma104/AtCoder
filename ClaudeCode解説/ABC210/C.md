# ABC210 C - Colorful Candies

[問題ページ](https://atcoder.jp/contests/abc210/tasks/abc210_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：窓をずらす**

## 問題の要約

N 個のキャンディから、連続する K 個をもらいます。色の種類の最大の数を求めてください。

- N ≤ 3×10^5

## 考え方

K 個の窓を、1つずつ右にずらします。ずらすときに変わるのは、**左から1個出て、右から1個入る**だけです。

色ごとの個数を辞書で持っておきます。個数が 0 になった色は、辞書から消します。すると、辞書の大きさがそのまま色の種類の数になります。

## 小さい例で確認

入力
```text
4 2
1 1 2 3
```

出力
```text
2
```

(1,2) や (2,3) で2種類です。

## コード

```python
N, K = map(int, input().split())
C = input().split()
count = {}
best = 0
for i, c in enumerate(C):
    count[c] = count.get(c, 0) + 1
    if i >= K:  # 左から1個出す
        old = C[i - K]
        count[old] -= 1
        if count[old] == 0:
            del count[old]
    best = max(best, len(count))
print(best)
```

計算量：O(N)

## 間違えやすいところ

- 個数が 0 の色を消さないと、種類の数が合わなくなります。

## 覚えておきたいこと

決まった長さの区間は、**出る1つと入る1つ**だけを更新する。
