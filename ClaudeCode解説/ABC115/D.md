# ABC115 D - Christmas

[問題ページ](https://atcoder.jp/contests/abc115/tasks/abc115_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：再帰**

## 問題の要約

レベル0バーガーはパティ1枚です。レベル L は「バン、レベル L−1、パティ、レベル L−1、バン」を順に重ねたものです。レベル N の下から X 層に、パティは何枚ありますか。

- N ≤ 50

## 考え方

レベル50は約 2^51 層もあるので、実際には作れません。レベルごとの**層の数**と**パティの数**だけを、先に計算しておきます。

`eat(L, x)` を「レベル L の下から x 層のパティの数」とすると、場所によって次のようになります。

- 1層目（バン）だけ → 0
- 真ん中のパティより下 → `eat(L−1, x−1)`
- 真ん中のパティまで → レベル L−1 の全部のパティ + 1
- それより上 → レベル L−1 の全部のパティ + 1 + `eat(L−1, 残り)`

毎回レベルが1つ下がるので、最大50回で終わります。

## 小さい例で確認

入力
```text
1 3
```

出力
```text
2
```

レベル1は B P P P B です。下から3層は B P P で、パティは2枚です。

## コード

```python
N, X = map(int, input().split())

layers = [1]  # レベルごとの層の数
patties = [1]  # レベルごとのパティの数
for _ in range(N):
    layers.append(layers[-1] * 2 + 3)
    patties.append(patties[-1] * 2 + 1)


def eat(L, x):
    if x <= 0:
        return 0
    if L == 0:
        return 1
    middle = layers[L - 1] + 2  # 真ん中のパティの位置
    if x < middle:
        return eat(L - 1, x - 1)
    if x == middle:
        return patties[L - 1] + 1
    # 一番上のバンまで食べる場合も、下のレベルの全部で止まる
    return patties[L - 1] + 1 + eat(L - 1, min(x - middle, layers[L - 1]))


print(eat(N, X))
```

計算量：O(N)

## 間違えやすいところ

- 文字列を実際に作ると、メモリが足りなくなります。

## 覚えておきたいこと

**自分の中に自分がある**構造は、大きさを先に計算して再帰で解く。
