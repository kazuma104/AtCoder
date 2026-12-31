# ABC061 C - Big Array

[問題ページ](https://atcoder.jp/contests/abc061/tasks/abc061_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：まとめて数える**

## 問題の要約

空の配列に「数 a を b 個入れる」操作を N 回行います。最後に、小さい方から K 番目の数を求めてください。

- N, a, b ≤ 10^5

## 考え方

実際に全部入れると最大 10^10 個になり、メモリに入りません。

(a, b) の組のまま、a の小さい順に並べます。小さい方から個数を足していき、合計が初めて **K 以上**になったときの a が答えです。

## 小さい例で確認

入力
```text
3 4
3 3
1 1
2 2
```

出力
```text
3
```

1が1個、2が2個で合計3個。3を足すと6個になり、4番目は 3 です。

## コード

```python
import sys
input = sys.stdin.readline

N, K = map(int, input().split())
pairs = sorted(tuple(map(int, input().split())) for _ in range(N))

count = 0
for a, b in pairs:
    count += b
    if count >= K:
        print(a)
        break
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ a が何回も出てくることがありますが、この方法ならそのままで大丈夫です。

## 覚えておきたいこと

同じものがたくさんあるときは、**(値, 個数) のまま**扱う。
