# ABC033 B - 町の合併

[問題ページ](https://atcoder.jp/contests/abc033/tasks/abc033_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：過半数の町を探す**

## 問題の要約

N 個の町の名前と人口があります。合計の人口の過半数の人口を持つ町があれば、その名前を、なければ `atcoder` を出力してください。

## 考え方

過半数とは、「半分より多い」ことです。割り算を避けて、`人口 × 2 > 合計` と書きます。

過半数の町は、多くても 1 つだけです。最初に答えを `atcoder` にしておき、見つかったら書きかえます。

## 小さい例で確認

入力
```text
3
a 10
b 3
c 4
```

出力
```text
a
```

合計は 17 で、10 × 2 = 20 > 17 です。

## コード

```python
N = int(input())
towns = [input().split() for _ in range(N)]
total = sum(int(p) for s, p in towns)
ans = "atcoder"
for s, p in towns:
    if int(p) * 2 > total:
        ans = s
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- ちょうど半分は、過半数ではありません。

## 覚えておきたいこと

「見つからないときの答え」を、**先に入れておく**。
