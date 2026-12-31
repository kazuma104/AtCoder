# ABC281 E - Least Elements

[問題ページ](https://atcoder.jp/contests/abc281/tasks/abc281_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい方から K 個の合計を木で求める**

## 問題の要約

数列 A の続いた M 個の区間を1つずつずらしながら、それぞれの区間の「小さい方から K 個の合計」を答えてください。

- N ≤ 2×10^5

## 考え方

区間を1つずらすと、1個入って1個出ます。「入れる」「出す」「小さい方から K 個の合計」ができる入れ物があればよいです。

全部の数に、小さい順の番号（順位）を付けておき、**BIT** を2つ使います。

- 順位ごとの個数（あるかないか）
- 順位ごとの値の合計

### 小さい方から K 個

BIT では、大きな飛び幅から順に、「進んでも個数が K を超えないなら進む」とすると、ちょうど K 個になる場所まで `log N` 回で着きます。進みながら合計も足せば、答えになります。

同じ値でも違う順位にしておけば、ちょうど K 個で止まれます。

## 小さい例で確認

入力
```text
5 3 2
3 1 4 1 5
```

出力
```text
4 2 5
```

(3,1,4) → 1+3、(1,4,1) → 1+1、(4,1,5) → 1+4 です。

## コード

```python
def main():
    N, M, K = map(int, input().split())
    A = list(map(int, input().split()))
    rank = [0] * N
    for r, i in enumerate(sorted(range(N), key=A.__getitem__), 1):
        rank[i] = r
    count = [0] * (N + 1)
    total = [0] * (N + 1)
    top = 1 << (N.bit_length() - 1)

    def add(i, c):
        a = A[i] * c
        j = rank[i]
        while j <= N:
            count[j] += c
            total[j] += a
            j += j & -j

    ans = []
    for i in range(N):
        add(i, 1)
        if i >= M:
            add(i - M, -1)
        if i >= M - 1:
            place = 0
            rest = K
            s = 0
            step = top
            while step:  # K 個を超えない所まで進む
                j = place + step
                if j <= N and count[j] <= rest:
                    place = j
                    rest -= count[j]
                    s += total[j]
                step >>= 1
            ans.append(s)
    print(*ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 毎回並べ替えると `N × M` になって間に合いません。

## 覚えておきたいこと

「小さい方から K 個」は、BIT の上を**大きな飛び幅から進む**と求まる。
