# ABC312 Ex - snukesnuke

[問題ページ](https://atcoder.jp/contests/abc312/tasks/abc312_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：もとになる短い文字列ごとに、使った回数を覚える**

## 問題の要約

N 人が順に、「S_i を k 回繰り返した文字列」のうち、まだ誰も使っていない最小の k のものをあだ名にします。それぞれの k を答えてください。

- 文字数の合計 ≤ 2×10^5

## 考え方

### もとの文字列

どの文字列も、「これ以上短い文字列の繰り返しにならない文字列 t」を何回か繰り返したもの、と1通りに表せます。`S_i = t` を p 回、とすると、S_i を k 回繰り返したものは、t を `p × k` 回繰り返したものです。

だから、t が違えば、あだ名が重なることはありません。t ごとに、「使われた回数」の集合を持てばよいです。

### 最小の k を探す

`p, 2p, 3p, …` のうち、まだ使われていない最小のものを探します。同じ (t, p) では、答えは大きくなるだけなので、**前回の続きから**探します。

p の倍数で、すでに使われているものは多くても「使われた数 ÷ p」個くらいなので、全部の p について合わせても、`N log N` くらいで済みます。

### t を求める

KMP 法の「前と後ろの一致する長さ」の表を作ると、文字列の一番短い周期 d が分かります。長さが d で割り切れれば、t は最初の d 文字です。

## 小さい例で確認

入力
```text
3
snuke
snuke
snukesnuke
```

出力
```text
1 2 2
```

もとの snuke を 1回、2回使った後なので、3人目は 2 × 2 = 4 回です。

## コード

```python
import sys


def period(s):  # 繰り返しのもとになる長さ
    n = len(s)
    fail = [0] * (n + 1)
    fail[0] = -1
    j = -1
    for i in range(n):
        while j >= 0 and s[i] != s[j]:
            j = fail[j]
        j += 1
        fail[i + 1] = j
    d = n - fail[n]
    return d if n % d == 0 else n


def main():
    S = sys.stdin.read().split()[1:]
    used = {}  # もとの文字列 → 使われた回数の集合
    start = {}  # (もとの文字列, p) → 次に調べる k
    ans = []
    for s in S:
        d = period(s)
        t = s[:d]
        p = len(s) // d
        done = used.setdefault(t, set())
        k = start.get((t, p), 1)
        while p * k in done:
            k += 1
        done.add(p * k)
        start[t, p] = k + 1
        ans.append(k)
    print(*ans)


main()
```

計算量：O(文字数の合計 + N log N)

## 間違えやすいところ

- 実際に繰り返した長い文字列を作ると、とても長くなって間に合いません。

## 覚えておきたいこと

繰り返しの文字列は、**もとの短い文字列と回数**の組で表す。
