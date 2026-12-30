# ABC268 Ex - Taboo

[問題ページ](https://atcoder.jp/contests/abc268/tasks/abc268_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：見つけたらすぐに最後の文字を消す**

## 問題の要約

文字列 S の文字をいくつか `*` に変えて、N 個の禁止文字列がどれも現れないようにします。変える最小の個数を求めてください。

- |S|、禁止文字列の長さの合計 ≤ 5×10^5

## 考え方

### 貪欲法

S を左から見ていき、禁止文字列が**完成した瞬間に、その最後の文字**を `*` にします。

どうせその範囲のどこか1文字は変えなければなりません。できるだけ右の文字を変えた方が、この後の禁止文字列もいっしょに消せる可能性が高いので、これが一番良いです。

### 速く見つける

「今の位置で終わる禁止文字列があるか」を、**エイホ・コラシック法**で調べます。

- 禁止文字列を全部入れたトライ木を作る
- 頂点ごとに「失敗したときに移る先（今の文字列の後ろの部分で、木の中にある一番長いもの）」を求める
- S を1文字読むごとに、頂点を1回移る
- その頂点か、失敗の先をたどった所に禁止文字列の終わりがあれば、完成している

`*` にしたら、もう前の文字とはつながらないので、根にもどります。

## 小さい例で確認

入力
```text
abcab
2
abc
b
```

出力
```text
2
```

b を2回消せば、abc も消えます。

## コード

```python
import sys
from array import array


def main():
    data = sys.stdin.buffer.read().split()
    S = data[0]
    words = data[2:]
    limit = sum(map(len, words)) + 1
    go = array("i", [0]) * (26 * limit)  # 頂点 v から文字 c で移る先
    bad = bytearray(limit)  # 禁止文字列が完成しているか
    size = 1
    for w in words:
        v = 0
        for c in w:
            k = v * 26 + c - 97
            if go[k] == 0:
                go[k] = size
                size += 1
            v = go[k]
        bad[v] = 1

    fail = [0] * size
    queue = [v for v in go[:26] if v]
    for v in queue:  # 根に近い頂点から順に
        f = fail[v]
        if bad[f]:
            bad[v] = 1
        base = v * 26
        line = go[f * 26:f * 26 + 26]  # 失敗したときの移り先を写す
        for c in range(26):
            to = go[base + c]
            if to:
                fail[to] = line[c]
                line[c] = to
                queue.append(to)
        go[base:base + 26] = line

    ans = 0
    v = 0
    for c in S:
        v = go[v * 26 + c - 97]
        if bad[v]:
            ans += 1
            v = 0
    print(ans)


main()
```

計算量：O(26 × 長さの合計 + |S|)

## 間違えやすいところ

- 長い文字列の途中で、別の短い禁止文字列が完成していることがあります。失敗の先の印も引き継ぎます。

## 覚えておきたいこと

たくさんの文字列を同時に探すのは、**エイホ・コラシック法**。範囲を1つ消すなら、できるだけ右を消す。
