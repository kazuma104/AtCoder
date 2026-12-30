# ABC167 D - Teleporter

[問題ページ](https://atcoder.jp/contests/abc167/tasks/abc167_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：周期を見つける**

## 問題の要約

町 i のテレポーターは町 A_i に移動します。町 1 から K 回使ったときの町を求めてください。

- N ≤ 2×10^5、K ≤ 10^18

## 考え方

町は N 個しかないので、N 回移動する間に、必ず**前にも来た町**に戻ります。そこからは同じ輪を回り続けます。

1. 来た町を順番にリストに入れ、「何番目に来たか」も覚える
2. 前にも来た町に着いたら、そこから先が輪
3. K が輪に入る前なら、リストからそのまま答える
4. 輪に入った後なら、`(K − 輪の始まり) を輪の長さで割った余り` で場所を求める

## 小さい例で確認

入力
```text
4 5
3 2 4 1
```

出力
```text
4
```

1→3→4→1→... は長さ3の輪で、5回目は4です。

## コード

```python
N, K = map(int, input().split())
A = [0] + list(map(int, input().split()))

route = []
order = [-1] * (N + 1)  # 何番目に来たか
now = 1
while order[now] == -1:
    order[now] = len(route)
    route.append(now)
    now = A[now]

start = order[now]  # 輪の始まり
length = len(route) - start
if K < start:
    print(route[K])
else:
    print(route[start + (K - start) % length])
```

計算量：O(N)

## 間違えやすいところ

- 町 1 が輪に入っているとは限りません。輪の前の部分を忘れないようにします。

## 覚えておきたいこと

とても大きい回数の移動は、**輪（周期）**を見つける。
