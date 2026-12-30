# ABC237 Ex - Hakata

[問題ページ](https://atcoder.jp/contests/abc237/tasks/abc237_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：含む・含まれるの関係と最大マッチング**

## 問題の要約

文字列 S の部分文字列のうち、回文をいくつか選びます。選んだもの同士で、一方が他方の部分文字列になってはいけません。最大で何個選べますか。

- |S| ≤ 200

## 考え方

### 回文の種類は少ない

長さ n の文字列に含まれる回文は、**最大でも n 種類**しかないことが知られています。だから、頂点は200個以下です。

### お互いに関係のないものを最大に選ぶ

「a は b の部分文字列」という関係を矢印とします。この関係は、「a が b に含まれ、b が c に含まれるなら、a は c に含まれる」という性質を持ちます。

このような関係で、「どの2つも関係がない」ように選べる最大の個数は、

```
(全部の個数) − (最大マッチング)
```

になります（**ディルワースの定理**）。ここでのマッチングは、左右に全部の回文を並べ、「左の a が右の b に含まれる」とき線を引いた二部グラフのものです。

最大マッチングは、「相手がいれば、ほかの相手に変えてもらえるか」を順に調べる方法で求めます。

## 小さい例で確認

入力
```text
abbaaca
```

出力
```text
3
```

"aa"、"bb"、"aca" です。"abba" を選ぶと "bb" が選べなくなります。

## コード

```python
import sys
sys.setrecursionlimit(10000)

S = input()
N = len(S)
words = set()
for center in range(2 * N):  # 回文の真ん中を決めて広げる
    l = center // 2
    r = l + center % 2
    while l >= 0 and r < N and S[l] == S[r]:
        words.add(S[l:r + 1])
        l -= 1
        r += 1
words = list(words)
V = len(words)
graph = [[j for j in range(V) if i != j and words[i] in words[j]] for i in range(V)]

partner = [-1] * V  # 右側の頂点の相手


def search(v, seen):
    for to in graph[v]:
        if to not in seen:
            seen.add(to)
            if partner[to] < 0 or search(partner[to], seen):
                partner[to] = v
                return True
    return False


matching = sum(search(v, set()) for v in range(V))
print(V - matching)
```

計算量：O(N³)

## 間違えやすいところ

- 同じ文字列は1回だけ数えます（集合を使う）。

## 覚えておきたいこと

「どの2つも関係がない」最大の集まりは、**全体 − 最大マッチング**（ディルワースの定理）。
