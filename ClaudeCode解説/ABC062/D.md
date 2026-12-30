# ABC062 D - 3N Numbers

[問題ページ](https://atcoder.jp/contests/abc062/tasks/arc074_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：境目を決める + ヒープ**

## 問題の要約

長さ 3N の数列から N 個を取り除き、残った 2N 個の「前半の合計 − 後半の合計」を最大にしてください。

- N ≤ 10^5

## 考え方

### 境目を決める

残した数の前半と後半の間に、境目があります。元の数列の k 番目を境目とすると、次のようになります。

- 前半：最初の k 個から、**大きい方 N 個**を選ぶ
- 後半：残りの 3N−k 個から、**小さい方 N 個**を選ぶ

k は N から 2N までの範囲です。

### 選ぶ N 個の合計を速く更新する

k を1つ増やすと、前半に数が1つ増えます。「大きい方 N 個」を保つには、新しい数を入れて、**一番小さい数を捨てる**だけです。

一番小さい数をすぐ取り出せる**優先度付きキュー**（`heapq`）を使えば、1回 log N で更新できます。

後半は、数列を逆から見て、符号を変えて同じことをします。小さい方を選ぶことは、符号を変えると大きい方を選ぶことと同じだからです。

## 小さい例で確認

入力
```text
2
3 1 4 1 5 9
```

出力
```text
1
```

境目を3番目の後にすると、前半は 3, 4 で7、後半は 1, 5 で6。差は1です。

## コード

```python
import heapq

N = int(input())
a = list(map(int, input().split()))


def largest_sums(values):
    # 最初の N, N+1, ..., 2N 個から、大きい方 N 個を選んだ合計
    heap = values[:N]
    heapq.heapify(heap)
    total = sum(heap)
    result = [total]
    for x in values[N:2 * N]:
        # x を入れて、一番小さいものを捨てる
        total += x - heapq.heappushpop(heap, x)
        result.append(total)
    return result


front = largest_sums(a)
back = largest_sums([-x for x in reversed(a)])  # 後半は符号を変える
back.reverse()
print(max(f + b for f, b in zip(front, back)))
```

計算量：O(N log N)

## 間違えやすいところ

- 後半は逆から計算しているので、前半と組にするときに順番を逆に戻します。

## 覚えておきたいこと

「上位 N 個の合計」を保ち続けるには**優先度付きキュー**。
