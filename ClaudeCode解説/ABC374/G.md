# ABC374 G - Only One Product Name

[問題ページ](https://atcoder.jp/contests/abc374/tasks/abc374_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行き来できるものをまとめて、最小の道の数を求める**

## 問題の要約

2文字の商品名が N 個あります。いくつかの文字列のリストを作り、「どの商品名も、どれかの文字列の中に続けて現れる」「商品名でない2文字が現れない」ようにします。文字列の個数の最小を求めてください。

- N ≤ 676

## 考え方

### 道でおおう

商品名を頂点とし、`AB → BC` のように、続けて書けるものに矢印を張ります。リストの文字列は、この上の**道**になります（同じ所を何度通ってもよい）。全部の頂点を通る道の、最小の本数を求める問題です。

### 手順

1. **行き来できる頂点**（強連結成分）は、1本の道で全部まわれるので、1つにまとめる
2. まとめたものの間で、「行ける」（途中に何個あってもよい）なら矢印を張る。同じ頂点を何度通ってもよいので、これでよい
3. 輪のないグラフの、道の最小の本数は、`（頂点の数） − （最大マッチング）`。つながる所を1つ選ぶたびに、道が1本減るため

行けるかどうかは、676 個の頂点の集合を**1つの整数のビット**で持ち、ワーシャル・フロイド法と同じ形で求めます。

最大マッチングも、「まだ調べていない相手の集合」をビットで持つと、とても速く計算できます。

## 小さい例で確認

入力
```text
7
AB
BC
CA
CD
DE
DF
XX
```

出力
```text
3
```

AB, BC, CA は輪です。ABCABCDE、CDF、XX の3つです。

## コード

```python
import sys
sys.setrecursionlimit(10000)

N = int(input())
S = [input() for _ in range(N)]
reach = []
for s in S:
    mask = 0
    for j, t in enumerate(S):
        if s[1] == t[0]:
            mask |= 1 << j
    reach.append(mask)
for k in range(N):
    for i in range(N):
        if reach[i] >> k & 1:
            reach[i] |= reach[k]
# 行き来できるもののうち、番号が一番小さいものを代表にする
leaders = []
for i in range(N):
    if not any(reach[i] >> j & 1 and reach[j] >> i & 1 for j in range(i)):
        leaders.append(i)
all_leaders = sum(1 << i for i in leaders)
partner = [-1] * N  # 右側の頂点の相手


def match(v):
    global rest
    while True:
        can = reach[v] & rest & ~(1 << v)
        if can == 0:
            return False
        low = can & -can
        rest ^= low
        u = low.bit_length() - 1
        if partner[u] < 0 or match(partner[u]):
            partner[u] = v
            return True


matching = 0
for v in leaders:
    rest = all_leaders
    if match(v):
        matching += 1
print(len(leaders) - matching)
```

計算量：O(N³ ÷ 64) くらい

## 間違えやすいところ

- 輪をまとめずにマッチングを取ると、輪の中だけで組が閉じてしまい、本数が 0 になってしまいます。

## 覚えておきたいこと

道の最小の本数は、**強連結成分をまとめて → 行ける所に矢印 → 最大マッチング**。
