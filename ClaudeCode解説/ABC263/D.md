# ABC263 D - Left Right Operation

[問題ページ](https://atcoder.jp/contests/abc263/tasks/abc263_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左から、右からの最小を合わせる**

## 問題の要約

数列 A の先頭の x 個を L に、最後の y 個を R に置きかえます（x, y は 0 でもよい）。合計の最小値を求めてください。

- N ≤ 2×10^5

## 考え方

`left[i]` = 最初の i 個について、「先頭から何個かを L にする」ときの合計の最小、とします。i 個全部を L にするか、i 番目は A のままにするかなので、

```
left[i] = min(L × i,  left[i−1] + A_i)
```

同じように、`right[i]` = 最後の i 個についての最小、も計算します。

全体は、「最初の i 個」と「残りの N − i 個」に分けて、`left[i] + right[N−i]` の最小が答えです。x + y が N を超えるときは、R が上書きするだけなので、超えない場合だけ考えれば十分です。

## 小さい例で確認

入力
```text
4 3 2
5 1 4 9
```

出力
```text
8
```

後ろ2つを 2 にするより、全部 2 にする 8 の方が小さいです（5+1+2+2 = 10）。

## コード

```python
N, L, R = map(int, input().split())
A = list(map(int, input().split()))


def best(values, x):  # 最初の i 個の最小（先頭から何個かを x にできる）
    result = [0]
    for i, a in enumerate(values, 1):
        result.append(min(x * i, result[-1] + a))
    return result


left = best(A, L)
right = best(A[::-1], R)
print(min(left[i] + right[N - i] for i in range(N + 1)))
```

計算量：O(N)

## 間違えやすいところ

- L や R、A はマイナスのこともあります。

## 覚えておきたいこと

「左から」と「右から」の操作は、**別々に最小を求めて、境目を全部試す**。
