# ABC279 E - Cheating Amidakuji

[問題ページ](https://atcoder.jp/contests/abc279/tasks/abc279_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：上からの場所と、下からの行き先を合わせる**

## 問題の要約

縦棒 N 本、横棒 M 本のあみだくじがあります。縦棒 1 の上から始めるとき、横棒 i だけを消した場合に着く縦棒を、i = 1〜M のそれぞれについて答えてください。

- N, M ≤ 2×10^5

## 考え方

横棒 i を消した道は、次の2つに分けられます。

1. **上の部分**：横棒 1〜i−1 を通った後の場所 `p`（消しても変わらない）
2. **下の部分**：場所 p から、横棒 i+1〜M を通って着く場所

### 下からの行き先

`goal[j]` = 「今の高さで縦棒 j にいると、最後にどこに着くか」とします。一番下では `goal[j] = j` です。

横棒を**下から順に**足していくと、横棒 a（a と a+1 の間）の上では、`goal[a]` と `goal[a+1]` が**入れかわる**だけです。

だから、最初に上から順に p を全部求めておき、次に下から goal を更新しながら、`goal[p]` を答えます。

## 小さい例で確認

入力
```text
3 2
1 2
```

出力
```text
1
2
```

1本目を消すと、1 のまま動きません。2本目を消すと 2 に着きます。

## コード

```python
N, M = map(int, input().split())
A = list(map(int, input().split()))
# place[i] = 横棒 i の手前での場所
place = []
p = 1
for a in A:
    place.append(p)
    if p == a:
        p = a + 1
    elif p == a + 1:
        p = a

goal = list(range(N + 2))
ans = [0] * M
for i in range(M - 1, -1, -1):  # 下から
    ans[i] = goal[place[i]]
    a = A[i]
    goal[a], goal[a + 1] = goal[a + 1], goal[a]
print("\n".join(map(str, ans)))
```

計算量：O(N + M)

## 間違えやすいところ

- 答えてから、横棒 i を goal に足します（順番が逆だと、消したことになりません）。

## 覚えておきたいこと

「1つだけ消す」問題は、**前からの結果と後ろからの結果**を合わせる。
