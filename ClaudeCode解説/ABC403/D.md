# ABC403 D - Forbidden Difference

[問題ページ](https://atcoder.jp/contests/abc403/tasks/abc403_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：D ずつ離れた列ごとに、DP で残す**

## 問題の要約

数列 A から要素を消して、どの2つの差も D にならないようにします。最小で何個消せばよいですか。

- N ≤ 2×10^5、D, A_i ≤ 10^6

## 考え方

差が D になる相手は、値が `x − D` と `x + D` のものだけです。だから、値を `x, x + D, x + 2D, …` という列に分ければ、列ごとに別々に考えられます。

列の中では、「**隣同士の値を、両方は残せない**」という問題です。同じ値は、残すなら全部残し、消すなら全部消します。

値ごとの個数を c とすると、

- `keep` = 今の値を残すときの、残せる最大の個数 = （前の値を消したとき） + c
- `skip` = 今の値を消すときの最大 = max（前の keep, 前の skip）

### D = 0 のとき

同じ値が2つあるとだめなので、値の種類ごとに1つだけ残せます。

## 小さい例で確認

入力
```text
5 2
3 1 4 1 5
```

出力
```text
1
```

奇数の列 1, 1, 3, 5 では、3 を消します。4 は残せます。

## コード

```python
N, D = map(int, input().split())
A = list(map(int, input().split()))
if D == 0:
    print(N - len(set(A)))
else:
    TOP = 10**6 + 1
    count = [0] * TOP
    for a in A:
        count[a] += 1
    left = 0  # 残せる個数
    for r in range(min(D, TOP)):
        keep = skip = 0
        for x in range(r, TOP, D):
            keep, skip = skip + count[x], max(keep, skip)
        left += max(keep, skip)
    print(N - left)
```

計算量：O(N + 値の最大)

## 間違えやすいところ

- D = 0 のときは、別に考えます。

## 覚えておきたいこと

「差が D」の問題は、**D で割った余りごとの列**に分けて、隣同士の DP にする。
