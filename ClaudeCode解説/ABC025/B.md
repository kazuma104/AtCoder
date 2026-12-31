# ABC025 B - 双子とスイカ割り

[問題ページ](https://atcoder.jp/contests/abc025/tasks/abc025_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：東をプラス、西をマイナスにする**

## 問題の要約

N 回の移動で、方角（East か West）と距離 d が与えられます。実際に進む距離は、d が A より小さければ A、B より大きければ B、それ以外は d です。最後の位置を、`East 距離` か `West 距離`（もとの場所なら `0`）で出力してください。

## 考え方

東をプラス、西をマイナスとして、位置を 1 つの整数で持ちます。

進む距離は、「A 以上 B 以下におさめる」ことなので、`min(max(d, A), B)` と書けます。

最後に、プラスなら East、マイナスなら West、0 なら 0 を出力します。

## 小さい例で確認

入力
```text
2 5 10
East 7
West 3
```

出力
```text
East 2
```

東へ 7、西へ 5 進みます。

## コード

```python
N, A, B = map(int, input().split())
x = 0
for _ in range(N):
    s, d = input().split()
    d = min(max(int(d), A), B)
    if s == "East":
        x += d
    else:
        x -= d
if x > 0:
    print("East", x)
elif x < 0:
    print("West", -x)
else:
    print(0)
```

計算量：O(N)

## 間違えやすいところ

- 西のときの距離は、マイナスを取って出力します。

## 覚えておきたいこと

反対向きの 2 つは、**プラスとマイナス**で 1 つの数にまとめる。
