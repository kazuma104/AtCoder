# ABC395 D - Pigeon Swap

[問題ページ](https://atcoder.jp/contests/abc395/tasks/abc395_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：巣に名札を付けて、名札だけを入れかえる**

## 問題の要約

N 羽の鳩が、N 個の巣に1羽ずついます。「鳩 a を巣 b へ移す」「巣 a と巣 b の鳩を全部入れかえる」「鳩 a がいる巣を答える」を Q 回行ってください。

- N ≤ 10^6、Q ≤ 3×10^5

## 考え方

巣の鳩を全部動かすと、時間がかかります。そこで、鳩は「**箱**」に入っていて、巣には箱が1つずつ置いてある、と考えます。

- `box[鳩]` = 鳩が入っている箱
- `place[箱]` = 箱が置いてある巣
- `here[巣]` = 巣に置いてある箱

すると、

- 移す：`box[a] = here[b]`
- 入れかえ：2つの**箱の場所だけ**を入れかえる（here と place を直す）
- 答える：`place[box[a]]`

どれも O(1) です。

## 小さい例で確認

入力
```text
6 8
1 2 4
1 3 6
3 2
2 4 5
3 2
1 4 2
2 1 2
3 4
```

出力
```text
4
5
1
```

公式の例と同じ流れです。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
box = list(range(N + 1))
place = list(range(N + 1))
here = list(range(N + 1))
for _ in range(Q):
    q = list(map(int, input().split()))
    if q[0] == 1:
        box[q[1]] = here[q[2]]
    elif q[0] == 2:
        a, b = q[1], q[2]
        x, y = here[a], here[b]
        here[a], here[b] = y, x
        place[x], place[y] = b, a
    else:
        print(place[box[q[1]]])
```

計算量：O(N + Q)

## 間違えやすいところ

- 入れかえるときは、`here` と `place` の両方を直します。

## 覚えておきたいこと

「まとめて入れかえる」は、**中身を動かさずに、名札（箱の場所）だけを入れかえる**。
