# ABC372 C - Count ABC Again

[問題ページ](https://atcoder.jp/contests/abc372/tasks/abc372_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：変えた文字のまわりだけ数え直す**

## 問題の要約

文字列 S の X 番目の文字を C に変える操作を Q 回行います。そのたびに、S に `ABC` が何か所あるか答えてください。

- N, Q ≤ 2×10^5

## 考え方

1文字変えても、影響があるのは、その文字を含む3か所（X−2, X−1, X から始まる3文字）だけです。

1. 変える前に、この3か所にある `ABC` の個数を引く
2. 文字を変える
3. 変えた後の3か所の個数を足す

最初の個数だけ、全体を数えておきます。

## 小さい例で確認

入力
```text
7 4
ABCDABC
4 B
3 A
5 C
4 G
```

出力
```text
2
1
1
0
```

公式の例と同じです。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
S = ["", ""] + list(input().strip()) + ["", ""]  # 端のために空の文字を置く
count = "".join(S).count("ABC")


def around(x):
    return sum(S[i] == "A" and S[i + 1] == "B" and S[i + 2] == "C" for i in range(x - 2, x + 1))


for _ in range(Q):
    x, c = input().split()
    x = int(x) + 1
    count -= around(x)
    S[x] = c
    count += around(x)
    print(count)
```

計算量：O(N + Q)

## 間違えやすいところ

- 毎回全部を数えると、N × Q 回になります。

## 覚えておきたいこと

1か所だけの変更は、**関係のある所だけ引いて、足し直す**。
