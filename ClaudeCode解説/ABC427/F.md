# ABC427 F - Not Adjacent

[問題ページ](https://atcoder.jp/contests/abc427/tasks/abc427_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前半と後半に分け、つなぎ目だけ気をつける**

## 問題の要約

数列 A から、隣り合わないように要素を選び、合計が M の倍数になるようにします（何も選ばない場合も数える）。選び方の個数を求めてください。

- N ≤ 60、M ≤ 10^9

## 考え方

60 個から隣り合わないように選ぶ方法は約 4×10^12 通りあり、多すぎます。30 個ずつの前半と後半に分ければ（**半分全列挙**）、それぞれ約 200 万通りです。

気をつけるのは、つなぎ目です。前半の最後と後半の最初を、両方選んではいけません。だから、

- 前半：最後を選んでいないもの L0、選んだもの L1
- 後半：最初を選んでいないもの R0、選んだもの R1

に分け、使える組は `L0 と (R0 + R1)`、`L1 と R0` です。

### 余りの一覧を作る

1つずつ要素を加えながら、「最後を選んでいない余りの一覧」と「選んだ余りの一覧」を、numpy の配列で作ります。

### 組を数える

前半の余り x に対して、後半の余りが `(M − x) mod M` のものを数えます。後半を並べておき、**二分探索**（`searchsorted`）で個数を求めます。

## 小さい例で確認

入力
```text
4 4
3 1 2 1
```

出力
```text
2
```

何も選ばない（合計 0）と、1番目と4番目（3 + 1 = 4）の 2 通りです。

## コード

```python
import numpy as np

N, M = map(int, input().split())
A = list(map(int, input().split()))


def sums(items):  # (最後を選んでいない余りの一覧, 最後を選んだ余りの一覧)
    no = np.zeros(1, dtype=np.int64)
    yes = np.zeros(0, dtype=np.int64)
    for a in items:
        no, yes = np.concatenate((no, yes)), (no + a) % M
    return no, yes


def count(x, y):
    y = np.sort(y)
    want = np.sort((M - x) % M)
    return int((np.searchsorted(y, want, "right") - np.searchsorted(y, want, "left")).sum())


h = N // 2
l0, l1 = sums(A[:h])
r0, r1 = sums(A[h:][::-1])  # 逆から加えると、「最後」が後半の最初になる
print(count(l0, np.concatenate((r0, r1))) + count(l1, r0))
```

計算量：O(1.62^{N/2} × N)

## 間違えやすいところ

- 後半は、逆の順に加えると、つなぎ目の要素が最後になります。

## 覚えておきたいこと

半分全列挙で「隣り合わない」条件があるときは、**つなぎ目を選んだかどうかで分ける**。
