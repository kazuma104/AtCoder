# ABC289 D - Step Up Robot

[問題ページ](https://atcoder.jp/contests/abc289/tasks/abc289_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行ける段を順に調べる**

## 問題の要約

ロボットは0段目から始めて、1回に A_1, …, A_N 段のどれかだけ上ります。モチのある段に着くと動けなくなります。ちょうど X 段目に着けるか判定してください。

- N ≤ 10、X ≤ 10^5

## 考え方

`can[i]` = i 段目に行けるか、という表を、下から順に作ります。

i 段目に行けるのは、「モチがなくて、行ける段 `i − A_j` があるとき」です。

モチのある段は、着いても先に進めないので、`can` を False にしておけば、そこから先へは進まないことになります。X 段目にはモチがないので、この扱いで困りません。

## 小さい例で確認

入力
```text
2
3 5
2
3 6
12
```

出力
```text
No
```

5, 8, 10, 11, 13 段目などには行けますが、12段目には行けません。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
M = int(input())
mochi = set(map(int, input().split()))
X = int(input())
can = [False] * (X + 1)
can[0] = True
for i in range(1, X + 1):
    if i not in mochi:
        can[i] = any(i >= a and can[i - a] for a in A)
print("Yes" if can[X] else "No")
```

計算量：O(NX)

## 間違えやすいところ

- `i − a` がマイナスになると、Python では後ろの要素を見てしまいます。

## 覚えておきたいこと

「行ける場所」は、**小さい方から順に表を埋める** DP。
