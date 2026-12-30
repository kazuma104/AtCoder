# ABC352 C - Standing On The Shoulders

[問題ページ](https://atcoder.jp/contests/abc352/tasks/abc352_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番上の1人だけ、頭の高さが使える**

## 問題の要約

N 人の巨人（肩の高さ A_i、頭の高さ B_i）を、肩の上に積み上げます。一番上の巨人の頭の高さの最大を求めてください。

- N ≤ 2×10^5

## 考え方

一番上の人以外は、肩の高さ A_i だけが足されます。一番上の人 i だけは B_i が足されるので、高さは、

```
（A の合計） − A_i + B_i
```

です。順番は、一番上以外は関係ありません。`B_i − A_i` が一番大きい人を、一番上にすればよいです。

## 小さい例で確認

入力
```text
3
4 10
5 8
2 9
```

出力
```text
18
```

(4 + 5 + 2) + 7 = 18 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
total = 0
head = 0
for _ in range(N):
    a, b = map(int, input().split())
    total += a
    head = max(head, b - a)
print(total + head)
```

計算量：O(N)

## 間違えやすいところ

- B が一番大きい人を一番上にするのが、いつも最善とは限りません。

## 覚えておきたいこと

1つだけ特別な扱いをするものは、**「特別にしたときの得」が一番大きいもの**を選ぶ。
