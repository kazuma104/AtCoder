# ABC010 C - 浮気調査

[問題ページ](https://atcoder.jp/contests/abc010/tasks/abc010_3) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：距離の計算**

## 問題の要約

高橋君は時刻の前後に点 A と点 B にいました。使える時間は T 分、速さは最大で毎分 V です。n 軒の家のうち、途中で寄れる家が1つでもあれば `YES`、なければ `NO` と出力してください。

## 考え方

### 1軒ずつ調べる

T 分で移動できる距離は、最大 `T × V` です。家 P に寄るときの最短の道のりは、A から P へまっすぐ行き、P から B へまっすぐ行く場合です。

```
AP + PB ≤ T × V なら寄れる
```

2点の距離は三平方の定理で求めます。

```
√((x の差)² + (y の差)²)
```

寄れる家が1軒でもあればよいので、Python の `any()` が使えます。

## 小さい例で確認

入力
```text
0 0 6 0 2 5
1
3 4
```

出力
```text
YES
```

移動できる距離は 2 × 5 = 10。寄り道の距離は 5 + 5 = 10 なので、ちょうど間に合います。

## コード

```python
from math import sqrt

xa, ya, xb, yb, T, V = map(int, input().split())
n = int(input())
houses = [tuple(map(int, input().split())) for _ in range(n)]


def distance(x1, y1, x2, y2):
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


limit = T * V
ok = any(distance(xa, ya, x, y) + distance(x, y, xb, yb) <= limit
         for x, y in houses)
print("YES" if ok else "NO")
```

計算量：O(n)

## 間違えやすいところ

- A から P までの距離だけでなく、P から B までの距離も必要です。
- ちょうど同じ距離の場合も寄れるので、`<` ではなく `<=` です。

## 覚えておきたいこと

「寄り道できるか」は、**寄り道した合計の距離**と上限を比べる。
