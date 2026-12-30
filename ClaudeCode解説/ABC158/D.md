# ABC158 D - String Formation

[問題ページ](https://atcoder.jp/contests/abc158/tasks/abc158_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：反転したことを覚えておく**

## 問題の要約

文字列に、「前後を反転する」「先頭か末尾に1文字追加する」操作を Q 回行います。最後の文字列を求めてください。

- |S| ≤ 10^5、Q ≤ 2×10^5

## 考え方

毎回本当に反転すると、1回に O(長さ) かかり、間に合いません。

そこで、「**今、反転しているかどうか**」だけを覚えておきます。反転しているときに「先頭に追加」と言われたら、本当は**末尾に**追加します。

両端への追加が速い `deque` を使い、最後に、反転していれば1回だけ本当に反転します。

## 小さい例で確認

入力
```text
a
3
2 1 p
1
2 1 c
```

出力
```text
cap
```

pa → 反転して ap → 先頭に c を追加して cap です。

## コード

```python
import sys
from collections import deque
input = sys.stdin.readline

s = deque(input().strip())
reverse = False
for _ in range(int(input())):
    query = input().split()
    if query[0] == "1":
        reverse = not reverse
    else:
        to_front = query[1] == "1"
        if to_front != reverse:
            s.appendleft(query[2])
        else:
            s.append(query[2])
if reverse:
    s.reverse()
print("".join(s))
```

計算量：O(|S| + Q)

## 間違えやすいところ

- 文字列の `+` で追加すると、毎回全部コピーされて遅くなります。

## 覚えておきたいこと

重い操作は、**「した」という印だけ**付けて、後でまとめて行う。
