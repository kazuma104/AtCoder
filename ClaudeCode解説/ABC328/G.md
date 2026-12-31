# ABC328 G - Cut and Reorder

[問題ページ](https://atcoder.jp/contests/abc328/tasks/abc328_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：A のどの部分を使ったかを、ビットで持つ**

## 問題の要約

数列 A を切り分けて並べ替え（切る場所1つにつきコスト C）、数を増減（1につきコスト1）して、B と同じにします。最小のコストを求めてください。

- N ≤ 22

## 考え方

### 並べ替えは1回でよい

切り分けと並べ替えは、1回にまとめられます。先に並べ替えてから、数を増減しても同じです。

### 左から順に置く

B の左から順に、「A のどの連続した部分を次に置くか」を決めます。A の使った要素の集合 S をビットで持つと、次に置く場所は、S の個数で決まります。

`dp[S]` = S の要素を、B の左から |S| 個のところに置き終わったときの、最小のコスト。

次に、まだ使っていない連続した部分 `[i, j]` を置くと、コストは `C + Σ |A − B|` です。最初の部分には C がかからないので、最後に C を1回引きます。

### 計算の回数

S と、その中で空いている連続した部分の組は、全部で約 `22 × 2^22` = 9200万個です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 1
3 1 4 1 5
9 2 6 5 3
```

出力
```text
12
```

うまく切って並べ替えてから数を直すと、合わせて 12 になります。

## コード

```python
def main():
    N, C = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    # diff[i * N + p] = |A[i] - B[p]|
    diff = [abs(a - b) for a in A for b in B]
    full = 1 << N
    INF = 1 << 61
    dp = [INF] * full
    dp[0] = 0
    count = bytearray(full)
    for S in range(1, full):
        count[S] = count[S >> 1] + (S & 1)
    for S in range(full - 1):
        base = dp[S] + C
        start = count[S]
        free = full - 1 - S
        while free:  # 使っていない場所 i から始める
            bit = free & -free
            free ^= bit
            T = S
            cost = base
            k = (bit.bit_length() - 1) * N + start
            while bit < full and not S & bit:
                cost += diff[k]
                T |= bit
                if cost < dp[T]:
                    dp[T] = cost
                bit <<= 1
                k += N + 1
    print(dp[full - 1] - C)


main()
```

計算量：O(N × 2^N)

## 間違えやすいところ

- 切る場所の数は「部分の数 − 1」です。

## 覚えておきたいこと

切って並べ替える問題は、**使った部分の集合**を状態にして、左から順に置く。
