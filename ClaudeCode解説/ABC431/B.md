# ABC431 B - Robot Weight

[問題ページ](https://atcoder.jp/contests/abc431/tasks/abc431_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：付いているかの印**

## 問題の要約

重さ X のロボットと、重さ W_i の部品が N 種類あります。Q 回、部品 P が付いていなければ付け、付いていれば外します。そのたびに全体の重さを出力してください。

## 考え方

部品ごとに、付いているかの印を持ちます。付けるときは足し、外すときは引いて、印を反対にします。

## 小さい例で確認

入力
```text
10
2
3 5
3
1
2
1
```

出力
```text
13
18
15
```

部品 1 を付け、2 を付け、1 を外します。

## コード

```python
X = int(input())
N = int(input())
W = list(map(int, input().split()))
on = [False] * N
for _ in range(int(input())):
    p = int(input()) - 1
    X += -W[p] if on[p] else W[p]
    on[p] = not on[p]
    print(X)
```

計算量：O(N + Q)

## 間違えやすいところ

- 印を反対にするのを忘れないようにします。

## 覚えておきたいこと

つけ外しは**印を `not` で反対にする**。
