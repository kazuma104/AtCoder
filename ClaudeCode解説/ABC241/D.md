# ABC241 D - Sequence Query

[問題ページ](https://atcoder.jp/contests/abc241/tasks/abc241_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並んだ列を保って二分探索**

## 問題の要約

空の列 A に、「x を加える」「x 以下で大きい方から k 番目を答える」「x 以上で小さい方から k 番目を答える」を Q 回行います（なければ −1）。

- Q ≤ 2×10^5、k ≤ 5

## 考え方

A をいつも**小さい順に並んだ列**にしておきます。`bisect.insort` を使えば、正しい場所に入れられます。

- x 以下のものは、`bisect_right(A, x)` 個。大きい方から k 番目は、その位置から k 個前
- x 以上のものは、`bisect_left(A, x)` から始まる。小さい方から k 番目は、その位置から k−1 個後

### 長いリストは遅い

途中に入れると、後ろを全部ずらすので、リストが長いと遅くなります。そこで、長さ 2000 以下の**短いリスト（バケット）**に分けて持ちます。長くなったら半分に分けます。どのバケットを見るかも、「それぞれの最後の数」のリストで二分探索します。

k は 5 以下なので、前後のバケットを1つ見れば足ります（分けたバケットの長さは 1000 以上）。

## 小さい例で確認

入力
```text
5
1 10
1 20
2 15 1
3 15 1
3 15 2
```

出力
```text
10
20
-1
```

15 以上は 20 だけなので、2番目はありません。

## コード

```python
import sys
from bisect import bisect_left, bisect_right, insort
input = sys.stdin.readline

buckets = []  # 短いリストに分けた A
last = []  # それぞれのバケットの最後の数
for _ in range(int(input())):
    query = list(map(int, input().split()))
    x = query[1]
    if query[0] == 1:
        if not buckets:
            buckets.append([x])
            last.append(x)
            continue
        i = min(bisect_left(last, x), len(last) - 1)
        insort(buckets[i], x)
        last[i] = buckets[i][-1]
        if len(buckets[i]) > 2000:  # 長くなったら半分に分ける
            b = buckets[i]
            buckets[i:i + 1] = [b[:1000], b[1000:]]
            last[i:i + 1] = [b[999], b[-1]]
    elif query[0] == 2:
        i = bisect_right(last, x)  # x より大きい数がある最初のバケット
        near = buckets[i - 1][-5:] if i > 0 else []
        if i < len(buckets):
            j = bisect_right(buckets[i], x)
            near = near + buckets[i][max(0, j - 5):j]
        k = query[2]
        print(near[-k] if len(near) >= k else -1)
    else:
        i = bisect_left(last, x)  # x 以上の数がある最初のバケット
        near = []
        if i < len(buckets):
            j = bisect_left(buckets[i], x)
            near = buckets[i][j:j + 5]
            if i + 1 < len(buckets):
                near = near + buckets[i + 1][:5]
        k = query[2]
        print(near[k - 1] if len(near) >= k else -1)
```

計算量：O(Q × (log Q + バケットの長さをずらす時間))

## 間違えやすいところ

- 個数が足りないときに `near[-k]` などを見るとエラーになるので、先に長さを確認します。

## 覚えておきたいこと

「x に近いものを探す」は、**並んだ列と二分探索**。長くなるなら、短いリストに分ける。
