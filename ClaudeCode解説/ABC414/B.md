# ABC414 B - String Too Long

[問題ページ](https://atcoder.jp/contests/abc414/tasks/abc414_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：作る前に長さを調べる**

## 問題の要約

文字 c_i を l_i 個ずつ順につなげた文字列を出力してください。長さが 100 をこえるなら `Too Long` を出力します。

- N ≤ 100、l_i ≤ 10^18

## 考え方

l_i はとても大きいので、先に文字列を作ると、メモリが足りなくなります。**長さの合計を先に計算**し、100 以下のときだけ作ります。

## 小さい例で確認

入力
```text
4
m 1
i 2
s 1
o 1
```

出力
```text
miiso
```

5 文字です。

## コード

```python
N = int(input())
P = []
for _ in range(N):
    c, l = input().split()
    P.append((c, int(l)))
if sum(l for c, l in P) > 100:
    print("Too Long")
else:
    print("".join(c * l for c, l in P))
```

計算量：O(N)

## 間違えやすいところ

- ちょうど 100 文字は出力します。

## 覚えておきたいこと

大きいものは、**作る前に大きさを確かめる**。
