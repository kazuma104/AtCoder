# ABC087 B - Coins

[問題ページ](https://atcoder.jp/contests/abc087/tasks/abc087_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：枚数の組み合わせを全部試す**

## 問題の要約

500 円玉が A 枚、100 円玉が B 枚、50 円玉が C 枚あります。合計をちょうど X 円にする選び方は何通りか求めてください。

- A, B, C ≤ 50

## 考え方

それぞれの枚数を 0 枚から全部試しても、51³ ≒ 13 万通りです。3 重の繰り返しで、合計が X になる場合を数えます。

## 小さい例で確認

入力
```text
2
2
2
100
```

出力
```text
2
```

100 円玉 1 枚か、50 円玉 2 枚です。

## コード

```python
A = int(input())
B = int(input())
C = int(input())
X = int(input())
ans = 0
for a in range(A + 1):
    for b in range(B + 1):
        for c in range(C + 1):
            if 500 * a + 100 * b + 50 * c == X:
                ans += 1
print(ans)
```

計算量：O(ABC)

## 間違えやすいところ

- 0 枚から A 枚までなので、`range(A + 1)` です。

## 覚えておきたいこと

組み合わせが少なければ、**重ねた繰り返しで全部試す**。
