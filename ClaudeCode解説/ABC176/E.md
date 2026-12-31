# ABC176 E - Bomber

[問題ページ](https://atcoder.jp/contests/abc176/tasks/abc176_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最大の行と列の組**

## 問題の要約

H×W のマス目に M 個の爆破対象があります。爆弾を1つ置くと、同じ行と同じ列の対象が爆破されます。最大で何個爆破できますか。

- H, W, M ≤ 3×10^5

## 考え方

マス (i, j) に置いたときの個数は、

```
行 i の個数 + 列 j の個数 − (そのマスに対象があれば 1)
```

最大は「行の最大 + 列の最大」か、それより 1 少ないかのどちらかです。

個数が最大の行が a 本、最大の列が b 本あるとします。その交わるマスは `a × b` 個です。そのうち1つでも**対象のないマス**があれば、引かずに済みます。

全部の対象を調べて、「最大の行と最大の列の交わるマス」にある個数を数えます。それが `a × b` と同じなら、1 を引きます。

## 小さい例で確認

入力
```text
2 3 3
2 2
1 1
1 3
```

出力
```text
3
```

行1は2個、列は全部1個。(1,2) には対象がないので 2 + 1 = 3 です。

## コード

```python
import sys
input = sys.stdin.readline

H, W, M = map(int, input().split())
row = [0] * (H + 1)
col = [0] * (W + 1)
targets = []
for _ in range(M):
    h, w = map(int, input().split())
    row[h] += 1
    col[w] += 1
    targets.append((h, w))

R, C = max(row), max(col)
crossings = row.count(R) * col.count(C)
filled = sum(1 for h, w in targets if row[h] == R and col[w] == C)
print(R + C - (1 if filled == crossings else 0))
```

計算量：O(H + W + M)

## 間違えやすいところ

- 全部のマスを調べると、900億個になります。

## 覚えておきたいこと

「最大か、最大 − 1 か」の問題は、**だめなマスの個数**をくらべる。
