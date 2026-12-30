# ABC314 D - LOWER

[問題ページ](https://atcoder.jp/contests/abc314/tasks/abc314_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全体の変更は、最後の1回だけが効く**

## 問題の要約

文字列 S に対して、「x 文字目を c に変える」「全部小文字にする」「全部大文字にする」を Q 回行った後の S を答えてください。

- N, Q ≤ 5×10^5

## 考え方

全体の変更を毎回行うと、`N × Q` で間に合いません。

全体の変更は、**最後の1回**だけが意味を持ちます（その前の変更は、上書きされる）。ただし、最後の全体変更の**後に**書き変えた文字は、そのまま残ります。

そこで、文字ごとに「最後に書き変えた時刻」を記録し、最後の全体変更の時刻と種類も記録します。最後に、書き変えた時刻が全体変更より前の文字だけ、大文字か小文字に直します。

## 小さい例で確認

入力
```text
7
AtCoder
5
1 4 i
3 0 a
1 5 b
2 0 a
1 4 Y
```

出力
```text
atcYber
```

最後の全体変更（小文字）の後に、4文字目が Y になります。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
S = list(input().strip())
time = [-1] * N  # 最後に書き変えた時刻
last, kind = -1, ""
for q in range(int(input())):
    t, x, c = input().split()
    if t == "1":
        S[int(x) - 1] = c
        time[int(x) - 1] = q
    else:
        last, kind = q, t
for i in range(N):
    if time[i] < last:
        S[i] = S[i].lower() if kind == "2" else S[i].upper()
print("".join(S))
```

計算量：O(N + Q)

## 間違えやすいところ

- 全体変更が1回もないときは、何も直しません。

## 覚えておきたいこと

全体への上書きは、**最後の1回と、その時刻**だけを覚える。
