# ABC140 F - Many Slimes

[問題ページ](https://atcoder.jp/contests/abc140/tasks/abc140_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい順の貪欲法**

## 問題の要約

1匹のスライムが、毎秒、全員が「自分より体力の小さいスライム」を1匹ずつ生みます。N 秒後の 2^N 匹の体力が、与えられた S と一致するようにできますか。

- N ≤ 18

## 考え方

最初のスライムは、S の中で一番大きいものです。

毎秒、今いるスライムが、残っている数の中から**自分より小さい一番大きい数**を産むのが最善です。大きいスライムを早く作るほど、後で産める数が増えるからです。

### 速く選ぶ

今いるスライムも、残りの数も、大きい順に並べておきます。残りの数を大きい方から見て、「次に産むスライム」より小さければ、その子にします。1回見るだけで、全員分が決まります。

全員が産めない秒があれば `No` です。

## 小さい例で確認

入力
```text
2
4 2 3 1
```

出力
```text
Yes
```

4 が 3 を産み、次の秒に 4 が 2 を、3 が 1 を産みます。

## コード

```python
N = int(input())
S = sorted(map(int, input().split()), reverse=True)

alive = [S[0]]
rest = S[1:]
ok = True
for _ in range(N):
    children = []
    next_rest = []
    i = 0  # 次に産むスライム
    for x in rest:
        if i < len(alive) and x < alive[i]:
            children.append(x)
            i += 1
        else:
            next_rest.append(x)
    if i < len(alive):  # 産めないスライムがいた
        ok = False
        break
    alive = sorted(alive + children, reverse=True)
    rest = next_rest
print("Yes" if ok else "No")
```

計算量：O(N × 2^N)

## 間違えやすいところ

- 「自分より小さい」なので、同じ体力は産めません。

## 覚えておきたいこと

増えていくものは、**大きいものから早く作る**。
