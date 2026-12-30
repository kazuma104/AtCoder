# ABC025 C - 双子と○×ゲーム

[問題ページ](https://atcoder.jp/contests/abc025/tasks/abc025_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ゲーム木の探索（ミニマックス）**

## 問題の要約

3×3 のマスに、直大（○、先手）と直子（×）が交互に書きます。隣り合うマスの文字が同じなら直大、違えば直子に、決められた点が入ります。2人が最善を尽くしたときの、それぞれの点を求めてください。

## 考え方

### 最後の盤面から考える

全部埋まった盤面なら、点数は計算できます。1つ前の盤面では、手番の人が**自分に一番有利な手**を選びます。これを繰り返せば、最初の盤面の結果が分かります。

得点の合計はいつも同じなので、直大の点だけを考えます。

- 直大の番：直大の点が**最大**になる手を選ぶ
- 直子の番：直大の点が**最小**になる手を選ぶ

### メモ化

置く順番は 9! = 約36万通りありますが、盤面の種類は 3^9 = 19683 以下です。同じ盤面の答えを覚えておけば、すぐに終わります。

## 小さい例で確認

入力
```text
0 0 0
0 0 0
1 0
0 0
0 0
```

出力
```text
0
1
```

点があるのは、左上と真ん中上の1か所だけです。直大がどう置いても、直子はこの2マスを違う文字にできます。

## コード

```python
from functools import lru_cache

b = [list(map(int, input().split())) for _ in range(2)]
c = [list(map(int, input().split())) for _ in range(3)]


def score(board):
    # 全部埋まった盤面での、直大の点
    total = 0
    for i in range(2):
        for j in range(3):
            if board[i * 3 + j] == board[(i + 1) * 3 + j]:
                total += b[i][j]
    for i in range(3):
        for j in range(2):
            if board[i * 3 + j] == board[i * 3 + j + 1]:
                total += c[i][j]
    return total


@lru_cache(maxsize=None)
def solve(board):
    turn = 9 - board.count(".")  # 置いた数
    if turn == 9:
        return score(board)
    mark = "o" if turn % 2 == 0 else "x"
    results = [solve(board[:i] + mark + board[i + 1:])
               for i in range(9) if board[i] == "."]
    return max(results) if mark == "o" else min(results)


naohiro = solve("." * 9)
total = sum(map(sum, b)) + sum(map(sum, c))
print(naohiro)
print(total - naohiro)
```

計算量：O(3^9 × 9) 以下

## 間違えやすいところ

- 直子は「自分の点を最大」にします。合計が一定なので、「直大の点を最小」と同じ意味です。
- 途中の盤面で点数を計算する必要はありません。

## 覚えておきたいこと

2人が最善を尽くすゲームは、**終わりから逆に** max と min を交互に取る。
