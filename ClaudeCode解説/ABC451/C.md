# ABC451 C - Understory

[問題ページ](https://atcoder.jp/contests/abc451/tasks/abc451_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番低い木から取り出す**

## 問題の要約

庭に、「高さ h の木を植える」「高さ h 以下の木を全部切る」を Q 回行います。毎回、木の本数を答えてください。

- Q ≤ 3×10^5

## 考え方

切るのは、いつも低い木からです。一番低い木をすぐに取り出せる**優先度付きキュー**を使います。

切るときは、一番低い木が h 以下である間、取り出します。1本の木は1回しか切られないので、取り出す回数は全部で Q 回以下です。

## 小さい例で確認

入力
```text
5
1 5
1 2
1 8
2 5
1 1
```

出力
```text
1
2
3
1
2
```

4 回目で 2 と 5 が切られます。

## コード

```python
import sys
from heapq import heappush, heappop

data = list(map(int, sys.stdin.buffer.read().split()))
trees = []
out = []
for i in range(1, len(data), 2):
    if data[i] == 1:
        heappush(trees, data[i + 1])
    else:
        while trees and trees[0] <= data[i + 1]:
            heappop(trees)
    out.append(len(trees))
print("\n".join(map(str, out)))
```

計算量：O(Q log Q)

## 間違えやすいところ

- 木が1本もないときに、一番低い木を見ようとすると、エラーになります。

## 覚えておきたいこと

「小さい方から消す」は**優先度付きキュー**。1つのものは1回しか消えない。
