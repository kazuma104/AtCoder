# ABC228 C - Final Day

[問題ページ](https://atcoder.jp/contests/abc228/tasks/abc228_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：満点を取ってもらう**

## 問題の要約

N 人が4日間の試験（各300点満点）を受け、3日目まで終わりました。それぞれの生徒が、4日目の後に上位 K 位以内に入る可能性があるか答えてください。

- N ≤ 10^5

## 考え方

生徒 i にとって一番良いのは、**自分が300点、ほかの全員が0点**のときです。

そのときに、3日目までの合計が K 番目に多い人の点数以上なら、K 位以内に入れます。

合計を大きい順に並べて K 番目の点数を `border` とすると、`自分の合計 + 300 ≥ border` なら `Yes` です。

## 小さい例で確認

入力
```text
3 1
100 100 100
200 200 200
200 200 201
```

出力
```text
No
Yes
Yes
```

600+300 = 900 点は 601 点以上ですが、300+300 = 600 点は足りません。

## コード

```python
import sys
input = sys.stdin.readline

N, K = map(int, input().split())
P = [sum(map(int, input().split())) for _ in range(N)]
border = sorted(P, reverse=True)[K - 1]
for p in P:
    print("Yes" if p + 300 >= border else "No")
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ点数は同じ順位なので、`>=` でくらべます。

## 覚えておきたいこと

「可能性があるか」は、**自分に一番都合のよい場合**だけを調べる。
