# ABC401 G - Push Simultaneously

[問題ページ](https://atcoder.jp/contests/abc401/tasks/abc401_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番長い移動を、二分探索で小さくする**

## 問題の要約

N 人の高橋くんと N 個のボタンがあります。1人が1つのボタンへ、秒速1メートル以下で歩き、全員が同時に押します。必要な時間の最小を求めてください。

- N ≤ 300、座標 ≤ 10^18

## 考え方

早く着いた人は待てばよいので、必要な時間は「一番長く歩く人の距離」です。人とボタンの組み合わせ方を選んで、**距離の最大を最小**にします。

「距離が D 以下の組だけを使って、全員を組にできるか」は、**二部マッチング**の問題です。D が大きいほどできやすいので、D を**二分探索**します。候補は、`300 × 300` = 9万個の距離だけです。

座標が大きいので、くらべるときは、距離の2乗を整数のまま使い、平方根は最後に1回だけ取ります。

マッチングは、1人ずつ、入れかえながら相手を探す方法（増加路）で求めます。1回の探索で、同じボタンは1回だけ調べます。

**PyPy** だと余裕を持って間に合います。

## 小さい例で確認

入力
```text
2
0 1
0 4
4 1
3 5
```

出力
```text
4.0
```

(0,1) → (4,1) で 4、(0,4) → (3,5) で √10 です。

## コード

```python
import sys
sys.setrecursionlimit(10**5)


def main():
    data = list(map(int, sys.stdin.read().split()))
    N = data[0]
    S = list(zip(data[1:1 + 2 * N:2], data[2:1 + 2 * N:2]))
    G = list(zip(data[1 + 2 * N::2], data[2 + 2 * N::2]))
    square = [[(x - a) ** 2 + (y - b) ** 2 for a, b in G] for x, y in S]
    # 人ごとに、近い順にボタンを並べておく
    near = [sorted(range(N), key=row.__getitem__) for row in square]

    def possible(limit):
        match = [-1] * N  # ボタン -> 人
        seen = [-1] * N

        def search(i, turn):
            row = square[i]
            for j in near[i]:
                if row[j] > limit:
                    break
                if seen[j] != turn:
                    seen[j] = turn
                    if match[j] < 0 or search(match[j], turn):
                        match[j] = i
                        return True
            return False

        return all(search(i, i) for i in range(N))

    values = sorted({d for row in square for d in row})
    low, high = -1, len(values) - 1  # low はできない、high はできる
    while high - low > 1:
        m = (low + high) // 2
        if possible(values[m]):
            high = m
        else:
            low = m
    print(values[high] ** 0.5)


main()
```

計算量：O(N³ log N)

## 間違えやすいところ

- 距離の2乗は 10^36 くらいになります。Python の整数なら、そのまま計算できます。

## 覚えておきたいこと

「最大を最小に」は**二分探索**。条件は「D 以下の組だけでマッチングできるか」。
