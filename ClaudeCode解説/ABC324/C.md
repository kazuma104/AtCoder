# ABC324 C - Error Correction

[問題ページ](https://atcoder.jp/contests/abc324/tasks/abc324_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前から同じ長さと、後ろから同じ長さ**

## 問題の要約

文字列 T' は、元の文字列 T と「同じ」「1文字挿入した」「1文字削除した」「1文字変えた」のどれかです。N 個の文字列 S_i のうち、T と同じである可能性があるものを全部答えてください。

- N ≤ 5×10^5、文字数の合計 ≤ 5×10^5

## 考え方

S と T' について、

- `a` = 前から何文字同じか
- `b` = 後ろから何文字同じか

を求めます。長さで場合を分けます。

- 長さが同じ：違う文字が1つ以下 → `a + b ≥ （長さ） − 1`
- T' の方が1文字長い（挿入された）：S の全部の文字が、前か後ろで合う → `a + b ≥ （S の長さ）`
- T' の方が1文字短い（削除された）：`a + b ≥ （T' の長さ）`
- それ以外：ありえない

1つの S を調べるのは、S の長さ程度の計算で済みます。

## 小さい例で確認

入力
```text
5 ababc
ababc
babc
abacbc
abdbc
abbac
```

出力
```text
4
1 2 3 4
```

同じ、挿入、削除、変更の順に1つずつです。

## コード

```python
import sys
input = sys.stdin.readline


def common(s, t):  # 前から同じ文字が続く長さ
    count = 0
    for x, y in zip(s, t):
        if x != y:
            break
        count += 1
    return count


N, T = input().split()
reverse_T = T[::-1]
ans = []
for i in range(1, int(N) + 1):
    S = input().strip()
    if abs(len(S) - len(T)) > 1:
        continue
    a = common(S, T)
    b = common(S[::-1], reverse_T)
    if len(S) == len(T):
        ok = a + b >= len(S) - 1
    else:
        ok = a + b >= min(len(S), len(T))
    if ok:
        ans.append(i)
print(len(ans))
print(*ans)
```

計算量：O(文字数の合計)

## 間違えやすいところ

- 長さの差が2以上のものを先に除かないと、毎回 T' の長さだけの計算になることがあります。

## 覚えておきたいこと

「1文字だけ違う」は、**前からの一致と後ろからの一致**の長さで判定できる。
