# ABC434 F - Concat (2nd)

[問題ページ](https://atcoder.jp/contests/abc434/tasks/abc434_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つなげたときの大小で並べ、最後の3つだけを考える**

## 問題の要約

N 個の文字列を好きな順につなげてできる N! 個の文字列を、辞書順に並べます。2番目のもの（1番目と同じこともある）を求めてください（長さの合計は 10^6 以下）。

## 考え方

### 1番目

`a + b < b + a` なら a を先にする、という順に並べると、つなげた文字列が一番小さくなります。

### 2番目

- `a + b = b + a` となる隣同士があれば、入れかえても同じ文字列なので、2番目は1番目と同じ
- なければ、どの並べ方も、「隣同士を小さい順に直していく」と、だんだん小さくなって、1番目になる。だから、2番目は、**1番目から隣同士を1か所だけ入れかえたもの**の中にある

入れかえる場所が後ろの方ほど、変わるのも後ろの方なので、小さくなります。ただし、場所が重なっている「最後の2つ」の入れかえと「その1つ前」の入れかえは、くらべてみないと分かりません。候補はこの2つだけです。

### 並べ替えを速くする

文字列は 30 万個あり、くらべる関数を何回も呼ぶと遅くなります。`a + b < b + a` は、「a を無限にくり返した文字列」と「b を無限にくり返した文字列」をくらべるのと同じです。そこで、まず**くり返した文字列の、最初の 64 文字**で並べます。それが同じものだけ、関数でくらべます（長さが 32 以下のもの同士なら、64 文字が同じなら、無限にくり返しても同じ）。

## 小さい例で確認

入力
```text
3
2
a
b
3
ab
a
b
2
aa
a
```

出力
```text
ba
abab
aaa
```

2つ目は、1番目が a, ab, b の aabb、2番目は、a, b, ab の abab です。

## コード

```python
import sys
from functools import cmp_to_key


def compare(a, b):
    x, y = a + b, b + a
    return -1 if x < y else 1 if x > y else 0


def main():
    data = sys.stdin.read().split()
    by_rule = cmp_to_key(compare)
    p = 1
    for _ in range(int(data[0])):
        N = int(data[p])
        S = data[p + 1:p + 1 + N]
        p += 1 + N
        items = sorted([((s * (64 // len(s) + 1))[:64], s) for s in S])
        S = []
        i = 0
        while i < N:
            j = i + 1
            long = len(items[i][1]) > 32
            while j < N and items[j][0] == items[i][0]:
                long = long or len(items[j][1]) > 32
                j += 1
            group = [s for _, s in items[i:j]]
            if j - i > 1 and long:
                group.sort(key=by_rule)
            S += group
            i = j
        same = False
        for a, b in zip(S, S[1:]):
            if a[0] == b[0] and a + b == b + a:
                same = True
                break
        if same:
            print("".join(S))
            continue
        head = "".join(S[:-3])
        tail = S[-3:]
        best = "".join(tail[:-2] + [tail[-1], tail[-2]])
        if N >= 3:
            best = min(best, tail[1] + tail[0] + tail[2])
        print(head + best)


main()
```

計算量：O(L log N)（L = 長さの合計）

## 間違えやすいところ

- 普通の辞書順で並べると、`b` と `ba` の順番をまちがえます。

## 覚えておきたいこと

文字列をつなげて最小にするには、**`a + b < b + a`** で並べる。2番目は、隣同士を1か所入れかえたもの。
