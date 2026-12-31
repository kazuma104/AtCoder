# ABC215 D - Coprime 2

[問題ページ](https://atcoder.jp/contests/abc215/tasks/abc215_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：倍数に印を付ける**

## 問題の要約

N 個の数 A と、どれとも互いに素な、1 以上 M 以下の整数を全部答えてください。

- N, M, A_i ≤ 10^5

## 考え方

k がどの A_i とも互いに素 ⇔ 2 以上のどの数 d も、「A のどれか」と「k」の**両方の約数にはならない**

そこで、2 以上の d ごとに、

1. d の倍数が A の中にあるかを調べる
2. あれば、M 以下の d の倍数に、全部 × 印を付ける

最後に、印のない数が答えです。d の倍数をたどる回数は、全体で約 10^5 × 12 回なので間に合います。

## 小さい例で確認

入力
```text
2 6
4 5
```

出力
```text
2
1
3
```

2 と 5 の倍数に印が付き、1 と 3 が残ります。

## コード

```python
N, M = map(int, input().split())
A = list(map(int, input().split()))
MAX = max(max(A), M)
exists = [False] * (MAX + 1)
for a in A:
    exists[a] = True

ok = [True] * (MAX + 1)
for d in range(2, MAX + 1):
    if any(exists[d::d]):
        for k in range(d, M + 1, d):
            ok[k] = False
answer = [k for k in range(1, M + 1) if ok[k]]
print(len(answer))
print("\n".join(map(str, answer)))
```

計算量：O(最大値 × log(最大値))

## 間違えやすいところ

- 全部の組の最大公約数を計算すると、100億回になります。
- 1 は、どの数とも互いに素です。

## 覚えておきたいこと

約数・倍数の条件は、**d ごとに倍数をたどる**。
