# ABC489 E - Two Santas

[問題ページ](https://atcoder.jp/contests/abc489/tasks/abc489_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残りをおおえる相手を、始まりの順に数える**

## 問題の要約

M 軒の家が輪に並んでいます。N 種類の計画があり、計画 i は、家 S_i から右へ L_i 軒に配ります。2つの計画を選んで、全部の家に配れる選び方の個数を求めてください。

- N ≤ 2×10^5、M ≤ 2N、L_i < M

## 考え方

1つの計画では、全部の家に配れません（L_i < M）。だから、違う 2 つの計画 i, j を選びます。

### 条件

計画 i は、`[S_i, S_i + L_i)` をおおいます。残りは `[S_i + L_i, S_i + M)` です。輪を切り開いて、計画 j を `S_j` と `S_j + M` の 2 か所に置くと、残りを全部おおう条件は、どちらかの置き方 [a, b) で、

```
a ≤ S_i + L_i　 かつ 　b ≥ S_i + M
```

です。2 か所の両方が当てはまることはありません（長さが M より短いため）。

### 数える

「a が小さい順」に区間を加えていき、「b が S_i + M 以上の個数」を **BIT** で数えます。i の質問は、a ≤ S_i + L_i の区間を全部加えた時点で答えます。

i から見て j がよいなら、j から見ても i がよいので、合計を 2 で割れば答えです。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 4
1 2
3 2
2 3
```

出力
```text
2
```

(1, 2) と (1, 3) でおおえます。計画 2 は 3, 4、計画 3 は 2, 3, 4 なので、家 1 が残ります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    top = 3 * M + 1
    add = [[] for _ in range(2 * M + 1)]  # a ごとの b
    ask = [[] for _ in range(2 * M + 1)]
    for i in range(2, 2 + 2 * N, 2):
        s, l = data[i], data[i + 1]
        add[s].append(s + l)
        add[s + M].append(s + M + l)
        ask[s + l].append(s + M)
    bit = [0] * (top + 1)
    added = 0
    ans = 0
    for a in range(1, 2 * M + 1):
        for b in add[a]:
            added += 1
            while b <= top:
                bit[b] += 1
                b += b & -b
        for c in ask[a]:
            ans += added
            c -= 1  # c - 1 以下の b の個数を引く
            while c:
                ans -= bit[c]
                c &= c - 1
    print(ans // 2)


main()
```

計算量：O(N log M)

## 間違えやすいところ

- 輪なので、始まりが番号の小さい方へもどる区間に注意します。

## 覚えておきたいこと

輪の区間は、**切り開いて 2 か所に置く**。「始まり ≤、終わり ≥」の 2 つの条件は、並べ替えと BIT。
