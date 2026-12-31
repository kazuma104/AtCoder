# ABC192 D - Base n

[問題ページ](https://atcoder.jp/contests/abc192/tasks/abc192_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1桁だけ特別**

## 問題の要約

数字の列 X を n 進法の数と見ます（n は X の最大の数字より大きい整数）。M 以下になる値は何種類ありますか。

- X は60桁以下、M ≤ 10^18

## 考え方

**2桁以上**なら、n が大きいほど値も大きくなります。だから、M 以下になる最大の n を**二分探索**で見つければ、そこまでの全部の n が条件を満たします。値は全部違うので、n の個数がそのまま答えです。

**1桁**のときは、n を変えても値が同じです。だから、M 以下なら1種類、そうでなければ 0 種類です。

## 小さい例で確認

入力
```text
12
10
```

出力
```text
6
```

n + 2 ≤ 10 なので n ≤ 8。n は 3〜8 の6種類です。

## コード

```python
X = input()
M = int(input())
d = max(map(int, X))


def value(n):
    result = 0
    for c in X:
        result = result * n + int(c)
    return result


if len(X) == 1:
    print(1 if int(X) <= M else 0)
else:
    ok, ng = d, M + 1
    ng = max(ng, d + 1)
    while ng - ok > 1:
        mid = (ok + ng) // 2
        if value(mid) <= M:
            ok = mid
        else:
            ng = mid
    print(ok - d)
```

計算量：O(桁数 × log M)

## 間違えやすいところ

- 1桁のときに二分探索すると、個数をとても大きく数えてしまいます。
- 入力は2行に分かれています。

## 覚えておきたいこと

「大きいほど大きくなる」なら**二分探索**。変わらない場合がないかに注意する。
