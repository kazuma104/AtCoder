# ABC028 C - 数を3つ選ぶマン

[問題ページ](https://atcoder.jp/contests/abc028/tasks/abc028_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全探索**

## 問題の要約

違う整数が5つあります。3つ選んだ合計として作れる数のうち、3番目に大きいものを求めてください。

## 考え方

5つから3つ選ぶ方法は10通りしかないので、全部作って並べます。

`itertools.combinations` を使うと、「3つ選ぶ」組を全部作れます。合計を `set` に入れて重複を消し、大きい順に並べて3番目を取ります。

## 小さい例で確認

入力
```text
1 2 3 4 5
```

出力
```text
10
```

大きい順に 3+4+5 = 12、2+4+5 = 11、次は 1+4+5 = 10 と 2+3+5 = 10 です。3番目に大きい数は 10 です。

## コード

```python
from itertools import combinations

numbers = list(map(int, input().split()))
sums = {sum(three) for three in combinations(numbers, 3)}
print(sorted(sums, reverse=True)[2])
```

計算量：O(1)（10通り）

## 間違えやすいところ

- 3番目は、0から始まる添字では `[2]` です。
- 1番目と2番目は決まっていますが、3番目は「一番小さい数を使う組」と「上から2番目を使わない組」のどちらになるか、数によって変わります。

## 覚えておきたいこと

「いくつか選ぶ」全部の組は `itertools.combinations`。
