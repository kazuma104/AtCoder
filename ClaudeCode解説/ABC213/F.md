# ABC213 F - Common Prefixes

[問題ページ](https://atcoder.jp/contests/abc213/tasks/abc213_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：接尾辞オートマトン**

## 問題の要約

S の k 文字目以降の文字列を S_k とします。k ごとに、S_k と S_1, ..., S_N の「先頭から一致する文字数」の合計を求めてください。

- N ≤ 10^6

## 考え方

とても長い文字列なので、**接尾辞オートマトン**という道具を使います（難しい内容なので、流れだけでもつかんでください）。

### 逆さまにする

S を逆さまにすると、S_k は「先頭から何文字か」（接頭辞）になり、「先頭の一致」は「**末尾の一致**」になります。

### 接尾辞オートマトンとは

文字列の中に出てくる全部の部分文字列を、「**出てくる場所（終わりの位置）が全く同じもの**」ごとにまとめたものです。まとまり（状態）の数は、最大でも 2N 個です。

それぞれの状態 v は、

- `length[v]`：まとまりの中の一番長い文字列の長さ
- `link[v]`：末尾を短くしていったとき、出てくる場所が増える最初の状態
- `count[v]`：出てくる回数

を持ちます。

### 合計の計算

接頭辞の状態から link をたどると、その末尾の文字列が、長い順に全部出てきます。末尾の長さが `length[link[v]] + 1` 〜 `length[v]` のものは、どれも `count[v]` 回出てきます。

「一致する文字数の合計」=「それぞれの長さの末尾が、何回出てくるかの合計」なので、

```
f(v) = f(link[v]) + (length[v] − length[link[v]]) × count[v]
```

を、短い状態から順に計算します。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
aba
```

出力
```text
4
2
2
```

S_1 = aba は、自分と3文字、ba と0文字、a と1文字一致して4です。S_2 = ba は自分とだけ2文字一致します。

## コード

```python
import sys
from array import array


def main():
    N = int(sys.stdin.readline())
    S = sys.stdin.readline().strip()[::-1]
    SIZE = 2 * N + 1
    go = array("i", [-1]) * (26 * SIZE)  # 文字を1つ加えたときの行き先
    link = [-1] * SIZE
    length = [0] * SIZE
    count = [0] * SIZE
    where = [0] * N  # それぞれの接頭辞の状態
    total = 1  # 状態の数
    last = 0
    for i in range(N):
        c = ord(S[i]) - 97
        now = total
        total += 1
        length[now] = i + 1
        count[now] = 1
        where[i] = now
        p = last
        while p >= 0 and go[26 * p + c] < 0:
            go[26 * p + c] = now
            p = link[p]
        if p < 0:
            link[now] = 0
        else:
            q = go[26 * p + c]
            if length[q] == length[p] + 1:
                link[now] = q
            else:  # q を2つに分ける
                clone = total
                total += 1
                length[clone] = length[p] + 1
                go[26 * clone:26 * clone + 26] = go[26 * q:26 * q + 26]
                link[clone] = link[q]
                while p >= 0 and go[26 * p + c] == q:
                    go[26 * p + c] = clone
                    p = link[p]
                link[q] = link[now] = clone
        last = now

    # 状態を長さの順に並べる
    start = [0] * (N + 2)
    for v in range(total):
        start[length[v] + 1] += 1
    for i in range(N + 1):
        start[i + 1] += start[i]
    order = [0] * total
    for v in range(total):
        order[start[length[v]]] = v
        start[length[v]] += 1

    for i in range(total - 1, 0, -1):  # 長い方から、出てくる回数を伝える
        v = order[i]
        count[link[v]] += count[v]
    f = [0] * total
    for i in range(1, total):
        v = order[i]
        p = link[v]
        f[v] = f[p] + (length[v] - length[p]) * count[v]
    print("\n".join(str(f[v]) for v in reversed(where)))


main()
```

計算量：O(26N)

## 間違えやすいところ

- 逆さまにしたので、答えも逆の順に出力します。

## 覚えておきたいこと

全部の部分文字列を扱う問題には、**接尾辞オートマトン**や接尾辞配列。
