# ABC364 C - Minimum Glutton

[問題ページ](https://atcoder.jp/contests/abc364/tasks/abc364_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：甘さだけ、しょっぱさだけで考える**

## 問題の要約

N 個の料理（甘さ A_i、しょっぱさ B_i）を好きな順に食べます。甘さの合計が X を超えるか、しょっぱさの合計が Y を超えたら、そこで食べるのをやめます。食べる個数の最小を求めてください。

- N ≤ 2×10^5

## 考え方

やめる理由は、「甘さが X を超える」か「しょっぱさが Y を超える」の、どちらか一方で十分です。

- 甘さで早くやめたいなら、甘い順に食べる
- しょっぱさで早くやめたいなら、しょっぱい順に食べる

それぞれで、合計が初めて超えるまでの個数を求め、小さい方を答えます。最後まで超えなければ、N 個です。

## 小さい例で確認

入力
```text
5 7 18
2 3 5 1 4
8 8 1 4 9
```

出力
```text
2
```

甘さで 5 + 4 = 9 > 7 です。

## コード

```python
N, X, Y = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))


def solve(values, limit):
    total = 0
    for i, v in enumerate(sorted(values, reverse=True), 1):
        total += v
        if total > limit:
            return i
    return N


print(min(solve(A, X), solve(B, Y)))
```

計算量：O(N log N)

## 間違えやすいところ

- 「超えたとき」にやめるので、超えた料理も食べた個数に入ります。

## 覚えておきたいこと

「どちらかを満たせばよい」なら、**別々に考えて、よい方を取る**。
