# ABC308 D - Snuke Maze

[問題ページ](https://atcoder.jp/contests/abc308/tasks/abc308_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：次の文字のマスにだけ進む**

## 問題の要約

H×W のマスに文字が書かれています。左上から右下まで、通ったマスの文字が `s, n, u, k, e, s, n, …` の順になるように進めるか判定してください。

- H, W ≤ 500

## 考え方

`snuke` の5文字は全部違うので、今いるマスの文字が分かれば、**次に進むべき文字は1つに決まります**（s → n → u → k → e → s）。

だから、「文字が次のものである隣のマスにだけ進める」という普通の迷路になります。左上が s であることを確かめてから、幅優先探索をします。

## 小さい例で確認

入力
```text
2 3
sns
euk
```

出力
```text
Yes
```

s → n → u → k と進むと、右下に着きます。

## コード

```python
def main():
    H, W = map(int, input().split())
    S = [input() for _ in range(H)]
    following = {"s": "n", "n": "u", "u": "k", "k": "e", "e": "s"}
    if S[0][0] != "s":
        print("No")
        return
    seen = [[False] * W for _ in range(H)]
    seen[0][0] = True
    queue = [(0, 0)]
    for i, j in queue:
        c = following[S[i][j]]
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < H and 0 <= b < W and S[a][b] == c and not seen[a][b]:
                seen[a][b] = True
                queue.append((a, b))
    print("Yes" if seen[-1][-1] else "No")


main()
```

計算量：O(HW)

## 間違えやすいところ

- 左上のマスが s でなければ、始められません。

## 覚えておきたいこと

決まった順番の文字をたどる問題は、**今の文字から次の文字が決まる**なら、普通の迷路と同じ。
