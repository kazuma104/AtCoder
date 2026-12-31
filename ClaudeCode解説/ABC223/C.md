# ABC223 C - Doukasen

[問題ページ](https://atcoder.jp/contests/abc223/tasks/abc223_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：半分の時間まで進める**

## 問題の要約

N 本の導火線をつなげたものに、左端と右端から同時に火をつけます。火がぶつかる場所は、左端から何 cm ですか。

- i 本目は長さ A_i cm、速さは毎秒 B_i cm
- N ≤ 10^5

## 考え方

片方から全部燃やすのにかかる時間は、`T = Σ A_i ÷ B_i` です。

両方から火をつけると、2つの火が燃やす時間の合計がちょうど T になったところでぶつかります。だから、ぶつかるのは **T ÷ 2** 秒後です。

左から順に進み、残り時間で1本を燃やしきれるなら次へ、燃やしきれないなら「残り時間 × 速さ」だけ進んで終わりです。

## 小さい例で確認

入力
```text
2
1 1
2 1
```

出力
```text
1.5
```

全部で3秒なので、1.5秒後、1.5 cm の場所です。

## コード

```python
N = int(input())
fuses = [tuple(map(int, input().split())) for _ in range(N)]
time = sum(a / b for a, b in fuses) / 2
place = 0
for a, b in fuses:
    if time > a / b:  # 燃やしきる
        time -= a / b
        place += a
    else:
        place += time * b
        break
print(place)
```

計算量：O(N)

## 間違えやすいところ

- 長さの半分ではなく、**時間**の半分です。

## 覚えておきたいこと

両側から近づく問題は、**かかる時間の合計の半分**を考える。
