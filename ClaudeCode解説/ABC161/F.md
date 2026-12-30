# ABC161 F - Division or Subtraction

[問題ページ](https://atcoder.jp/contests/abc161/tasks/abc161_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：約数で場合分け**

## 問題の要約

N と K（2 ≤ K ≤ N）があります。N が K の倍数なら N を `N÷K` に、そうでなければ `N−K` に変えることを、N < K になるまで繰り返します。最後に 1 になる K は何個ありますか。

- N ≤ 10^12

## 考え方

### K が N の約数でないとき

最初から引き算だけになります。N は K の倍数でないので、K を引いても倍数にはなりません。最後は `N を K で割った余り` です。これが 1 なのは、**K が N−1 の約数**のときです（1 は除く）。

### K が N の約数のとき

割れるだけ割って、割り切れなくなったら、後は引き算だけです。最後の値は、残った数を K で割った余りです。これが 1 かどうかを調べます。

約数は √N まで調べれば全部見つかり、最大でも数千個です。

## 小さい例で確認

入力
```text
6
```

出力
```text
3
```

N−1 = 5 の約数 5 と、6 の約数のうち 2（6→3→1）と 6（6→1）で3個です。

## コード

```python
def divisors(n):
    result = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            result.append(i)
            if i * i != n:
                result.append(n // i)
        i += 1
    return result


N = int(input())
count = len(divisors(N - 1)) - 1  # 1 を除く
for k in divisors(N):
    if k == 1:
        continue
    n = N
    while n % k == 0:
        n //= k
    if n % k == 1:
        count += 1
print(count)
```

計算量：O(√N)

## 間違えやすいところ

- N = 2 のとき、N−1 = 1 の約数は 1 だけなので 0 個です。

## 覚えておきたいこと

N が大きいときは、**約数だけが特別**になることが多い。
