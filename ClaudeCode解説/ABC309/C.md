# ABC309 C - Medicine

[問題ページ](https://atcoder.jp/contests/abc309/tasks/abc309_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：薬が減る日だけを調べる**

## 問題の要約

N 種類の薬があり、i 種類目は a_i 日間、毎日 b_i 錠飲みます。1日に飲む薬が初めて K 錠以下になるのは何日目ですか。

- N ≤ 3×10^5

## 考え方

1日に飲む数は、どれかの薬が終わった次の日（`a_i + 1` 日目）にだけ減ります。

最初の日の合計は、b の合計です。これが K 以下なら、答えは 1 です。

そうでなければ、薬を a の小さい順に並べ、終わったものを1つずつ引いていきます。合計が K 以下になったときの薬を i とすると、答えは `a_i + 1` 日目です。

同じ日に終わる薬がいくつかあっても、答えの日は同じになるので問題ありません。

## 小さい例で確認

入力
```text
4 8
6 3
2 5
1 9
4 2
```

出力
```text
3
```

1日目は 19 錠、2日目は 10 錠、3日目は 5 錠です。

## コード

```python
import sys
input = sys.stdin.readline

N, K = map(int, input().split())
drugs = sorted(tuple(map(int, input().split())) for _ in range(N))
total = sum(b for a, b in drugs)
if total <= K:
    print(1)
else:
    for a, b in drugs:
        total -= b
        if total <= K:
            print(a + 1)
            break
```

計算量：O(N log N)

## 間違えやすいところ

- a_i 日目までは飲むので、減るのは `a_i + 1` 日目からです。

## 覚えておきたいこと

日数が大きいときは、**変化のある日だけ**を調べる。
