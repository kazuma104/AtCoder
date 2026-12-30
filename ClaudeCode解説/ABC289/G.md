# ABC289 G - Shopping in AtCoder store

[問題ページ](https://atcoder.jp/contests/abc289/tasks/abc289_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：買う人数ごとの直線の、一番上を見る**

## 問題の要約

N 人の客（購買意欲 B_i）と M 個の商品（価値 C_j）があります。客 i は、`B_i + C_j ≥ 値段` なら商品 j を買います。それぞれの商品について、売り上げの最大値を求めてください。

- N, M ≤ 2×10^5

## 考え方

B を大きい順に並べます。商品 j を**ちょうど上から k 人**に売るなら、一番高い値段は `B_k + C_j` なので、売り上げは、

```
k × (B_k + C_j) = k × C_j + k × B_k
```

です。C_j を x と見ると、これは傾き k、切片 `k B_k` の**直線**です。答えは、N 本の直線の、x = C_j での最大値です。

### 一番上の直線だけを残す

傾きの小さい順に直線を並べ、「どの x でも一番上にならない直線」を取り除いていきます（**Convex Hull Trick**）。残った直線は、x が大きくなるにつれて、傾きの小さい順に一番上になります。

C を小さい順に調べれば、使う直線は一方向に進むだけなので、速く求まります。

## 小さい例で確認

入力
```text
3 2
100 200 300
10 50
```

出力
```text
420 500
```

C = 10 では、2人に 210 円で 420、C = 50 では、2人に 250 円で 500 です。

## コード

```python
def main():
    N, M = map(int, input().split())
    B = sorted(map(int, input().split()), reverse=True)
    C = list(map(int, input().split()))
    lines = []  # (傾き, 切片)
    for k, b in enumerate(B, 1):
        c = k * b
        while len(lines) >= 2:
            a1, c1 = lines[-2]
            a2, c2 = lines[-1]
            # 真ん中の直線 (a2, c2) が一番上になる所がないなら捨てる
            if (c - c1) * (a2 - a1) >= (c2 - c1) * (k - a1):
                lines.pop()
            else:
                break
        lines.append((k, c))
    ans = [0] * M
    i = 0
    for j in sorted(range(M), key=C.__getitem__):
        x = C[j]
        while i + 1 < len(lines) and lines[i][0] * x + lines[i][1] <= lines[i + 1][0] * x + lines[i + 1][1]:
            i += 1
        ans[j] = lines[i][0] * x + lines[i][1]
    print(*ans)


main()
```

計算量：O(N log N + M log M)

## 間違えやすいところ

- 割り算で交点を求めると誤差が出ます。掛け算でくらべます。

## 覚えておきたいこと

`a × x + b` の形の最大値をたくさん求めるなら、**直線の一番上**（Convex Hull Trick）。
