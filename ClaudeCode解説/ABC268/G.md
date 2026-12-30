# ABC268 G - Random Student ID

[問題ページ](https://atcoder.jp/contests/abc268/tasks/abc268_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：どちらが先かは半々**

## 問題の要約

英小文字の順番がランダムに決まるとき、N 人の名前を辞書順に並べたときの、それぞれの順位の期待値を求めてください（mod 998244353）。

- 文字の合計 ≤ 5×10^5

## 考え方

順位は「自分より前の人の数 + 1」です。期待値は、ほかの人ごとに「自分より前になる確率」を足せばよいです。

人 i の名前を S、ほかの人の名前を T とすると、

- T が S の先頭部分（接頭辞） → T が必ず前（確率 1）
- S が T の先頭部分 → T は必ず後（確率 0）
- どちらでもない → 初めて違う文字の順番で決まる。文字の順番はランダムなので、確率 **1/2**

S の接頭辞になっている名前の数を a、S を接頭辞に持つ名前の数を b とすると、

```
1 + a + (N − 1 − a − b) ÷ 2
```

a と b は、**トライ木**（文字を1つずつたどる木）を作れば求まります。S をたどる間に「名前の終わり」を通った回数が a、S の終わりの頂点より下にある名前の数が b です。

## 小さい例で確認

入力
```text
3
a
ab
c
```

出力
```text
499122178
499122179
2
```

a は 1 + 1/2 = 3/2、ab は 1 + 1 + 1/2 = 5/2、c は 1 + 2/2 = 2 です。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    names = data[1:]
    MOD = 998244353
    half = (MOD + 1) // 2
    child = [{}]  # トライ木の子
    end = [0]  # ここで終わる名前の数
    through = [0]  # ここを通る名前の数
    last = []
    for s in names:
        v = 0
        for c in s:
            if c not in child[v]:
                child[v][c] = len(child)
                child.append({})
                end.append(0)
                through.append(0)
            v = child[v][c]
            through[v] += 1
        end[v] = 1
        last.append(v)
    # 根からの道の上の、名前の終わりの数
    above = [0] * len(child)
    for v in range(len(child)):  # 親の番号は子より小さい
        for to in child[v].values():
            above[to] = above[v] + end[v]
    for v in last:
        a = above[v]
        b = through[v] - 1
        print((1 + a + (N - 1 - a - b) * half) % MOD)


main()
```

計算量：O(文字の合計)

## 間違えやすいところ

- 名前は全部違うので、同じ頂点で2つの名前が終わることはありません。

## 覚えておきたいこと

順位の期待値は、**ほかの1人ずつについて「自分より前になる確率」を足す**。
