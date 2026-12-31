# ABC250 C - Adjacent Swaps

[問題ページ](https://atcoder.jp/contests/abc250/tasks/abc250_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：数の場所を覚えておく**

## 問題の要約

1〜N のボールが並んでいます。「数 x のボールを右隣と入れかえる（右端なら左隣と）」操作を Q 回行った後の並びを答えてください。

- N, Q ≤ 2×10^5

## 考え方

x のボールを毎回探すと遅いので、2つの表を持ちます。

- `line[i]` = i 番目のボールの数
- `place[x]` = 数 x のボールの場所

入れかえるときは、**両方の表**を更新します。どちらも O(1) です。

## 小さい例で確認

入力
```text
3 2
1
3
```

出力
```text
2 3 1
```

1 を動かして 2 1 3、3 は右端なので左と入れかえて 2 3 1 です。

## コード

```python
N, Q = map(int, input().split())
line = list(range(N + 1))
place = list(range(N + 1))
for _ in range(Q):
    x = int(input())
    i = place[x]
    j = i + 1 if i < N else i - 1
    y = line[j]
    line[i], line[j] = y, x
    place[x], place[y] = j, i
print(*line[1:])
```

計算量：O(N + Q)

## 間違えやすいところ

- 相手のボールの場所も更新するのを忘れないようにします。

## 覚えておきたいこと

「数から場所」を知りたいときは、**逆向きの表**も一緒に持つ。
