# ABC297 E - Kth Takoyaki Set

[問題ページ](https://atcoder.jp/contests/abc297/tasks/abc297_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい順に作っていく**

## 問題の要約

N 種類のたこ焼き（値段 A_i）を、合わせて1個以上買います。支払う金額としてあり得るものの中で、K 番目に小さいものを答えてください。

- N ≤ 10、K ≤ 2×10^5

## 考え方

支払える金額は、「それより小さい、支払える金額」に、たこ焼きを1個足したものです。だから、小さい順に1つずつ作っていけます。

小さい順の列を `S = [0, …]` とします。種類 i ごとに、「S の何番目に A_i を足したものが、次の候補か」を指す番号 `p_i` を持ちます。

1. 全部の i について `S[p_i] + A_i` を計算し、一番小さいものを次の金額とする
2. その金額と同じになった i は、全部 p_i を1つ進める（同じ金額を2回数えないため）

これを K 回繰り返すだけです。1回に N 種類を見るので、全体で O(NK) です。

## 小さい例で確認

入力
```text
4 6
20 25 30 100
```

出力
```text
50
```

20, 25, 30, 40, 45, 50 の順です。

## コード

```python
def main():
    N, K = map(int, input().split())
    A = list(map(int, input().split()))
    S = [0]
    pointer = [0] * N
    candidate = A[:]  # S[pointer[i]] + A[i]
    for _ in range(K):
        x = min(candidate)
        S.append(x)
        for i in range(N):
            if candidate[i] == x:
                pointer[i] += 1
                candidate[i] = S[pointer[i]] + A[i]
    print(S[K])


main()
```

計算量：O(NK)

## 間違えやすいところ

- 0 円（1個も買わない）は、答えに数えません。

## 覚えておきたいこと

「小さい順に K 番目」は、**今までの答えから次の候補を作る**。優先度付きキューでもできる。
