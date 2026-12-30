# ABC024 C - 民族大移動

[問題ページ](https://atcoder.jp/contests/abc024/tasks/abc024_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：区間を広げる**

## 問題の要約

i 日目は、街 L_i〜R_i の間だけ自由に動けます。K 個の民族それぞれについて、街 S から街 T に着ける最も早い日を求めてください。

- D ≤ 10^4、K ≤ 100

## 考え方

### 行ける街はいつも「ひと続き」

ある日までに**いることができる街**の範囲を考えます。最初は S だけです。

その日に動ける範囲と、今いることができる範囲が**重なって**いれば、範囲をくっつけて広げられます。重ならなければ、その日は何も変わりません。

```
重なるとき:  left = min(left, L)、right = max(right, R)
```

ひと続きの範囲同士をくっつけるので、結果もいつもひと続きです。だから、左端と右端だけ覚えれば十分です。

### 答え

T が範囲に入った最初の日が答えです。1民族につき D 回の計算なので、全部で 100 × 10^4 = 100万回です。

## 小さい例で確認

入力
```text
10 3 1
4 6
1 4
5 9
5 2
```

出力
```text
2
```

街5から始めます。1日目に範囲は 4〜6、2日目に 1〜6 へ広がり、街2が入ります。

## コード

```python
import sys
input = sys.stdin.readline

N, D, K = map(int, input().split())
days = [tuple(map(int, input().split())) for _ in range(D)]
for _ in range(K):
    S, T = map(int, input().split())
    left = right = S  # 今いることができる範囲
    for day, (L, R) in enumerate(days, 1):
        if L <= right and left <= R:  # 範囲が重なる
            left = min(left, L)
            right = max(right, R)
        if left <= T <= right:
            print(day)
            break
```

計算量：O(DK)

## 間違えやすいところ

- 重なっているかの確認なしに広げてはいけません。
- N は 10^9 まであるので、街ごとの配列は作れません。

## 覚えておきたいこと

行ける場所がひと続きなら、**左端と右端だけ**管理する。
