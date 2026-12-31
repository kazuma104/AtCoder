# ABC187 D - Choose Me

[問題ページ](https://atcoder.jp/contests/abc187/tasks/abc187_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：差がどれだけ縮むか**

## 問題の要約

N 個の町に、青木派 A_i 人、高橋派 B_i 人がいます。演説した町では全員が高橋氏に、しない町では青木派だけが青木氏に投票します。高橋氏が勝つのに必要な、演説する町の最小の数を求めてください。

- N ≤ 2×10^5

## 考え方

「青木氏の票 − 高橋氏の票」の差を考えます。最初（演説なし）は、`A の合計` です。

町 i で演説すると、

- 青木氏は A_i 票減る
- 高橋氏は A_i + B_i 票増える

ので、差は `2 × A_i + B_i` 縮みます。これはほかの町に関係ないので、**大きい順**に演説し、差がマイナスになったら終わりです。

## 小さい例で確認

入力
```text
2
3 1
2 5
```

出力
```text
1
```

差は5。町2で演説すると 2×2+5 = 9 縮みます。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
gap = 0
effects = []
for _ in range(N):
    a, b = map(int, input().split())
    gap += a
    effects.append(2 * a + b)
effects.sort(reverse=True)

count = 0
for e in effects:
    gap -= e
    count += 1
    if gap < 0:
        break
print(count)
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ票数では勝ちになりません。差は 0 ではなく、マイナスにする必要があります。

## 覚えておきたいこと

選んだときに**差がどれだけ変わるか**を計算し、大きい順に選ぶ。
