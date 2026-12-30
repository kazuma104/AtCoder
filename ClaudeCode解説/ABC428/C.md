# ABC428 C - Brackets Stack Query

[問題ページ](https://atcoder.jp/contests/abc428/tasks/abc428_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：深さと、今までの深さの最小を積む**

## 問題の要約

空の文字列に、「最後に `(` か `)` を加える」「最後の文字を消す」を行い、そのたびに、正しいかっこ列か判定してください。

- Q ≤ 8×10^5

## 考え方

`(` を +1、`)` を −1 として左から足したものを**深さ**といいます。正しいかっこ列になるのは、

- 最後の深さが 0
- 途中の深さが、一度もマイナスにならない（深さの最小が 0）

のときです。

文字を加えるたびに、`(深さ, 今までの深さの最小)` を**スタック**に積みます。文字を消すときは、スタックの一番上を取り除けば、前の状態にもどります。判定は、一番上を見るだけです。

## 小さい例で確認

入力
```text
8
1 (
2
1 (
1 )
2
1 (
1 )
1 )
```

出力
```text
No
Yes
No
Yes
No
No
No
Yes
```

2 回目は空文字列なので Yes です。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    depth = [0]
    low = [0]
    out = []
    p = 1
    for _ in range(int(data[0])):
        if data[p] == "1":
            d = depth[-1] + (1 if data[p + 1] == "(" else -1)
            depth.append(d)
            low.append(min(low[-1], d))
            p += 2
        else:
            depth.pop()
            low.pop()
            p += 1
        out.append("Yes" if depth[-1] == 0 and low[-1] == 0 else "No")
    print("\n".join(out))


main()
```

計算量：O(Q)

## 間違えやすいところ

- 深さが 0 でも、途中で `)` が多くなった列は、正しくありません。

## 覚えておきたいこと

「最後を消す」がある問題は、**状態をスタックに積んでおく**。
